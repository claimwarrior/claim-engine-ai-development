"""Generate a review-only CloudFormation template locally; never invokes AWS."""
import json
from pathlib import Path

ref=lambda x: {'Ref':x}
get=lambda x,a: {'Fn::GetAtt':[x,a]}
sub=lambda x: {'Fn::Sub':x}

def role(service, statements):
    return {'Type':'AWS::IAM::Role','Properties':{
        'AssumeRolePolicyDocument':{'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':service},'Action':'sts:AssumeRole'}]},
        'Policies':[{'PolicyName':'ProjectOnly','PolicyDocument':{'Version':'2012-10-17','Statement':statements}}]}}

def allow(actions, resources):
    return {'Effect':'Allow','Action':actions,'Resource':resources}

def template():
    t={'AWSTemplateFormatVersion':'2010-09-09','Description':'REVIEW ONLY. Worker acquisition and all schedules disabled. No deployment authorized.',
       'Parameters':{
           'VpcId':{'Type':'AWS::EC2::VPC::Id'},'SubnetId':{'Type':'AWS::EC2::Subnet::Id'},
           'AmiId':{'Type':'AWS::EC2::Image::Id','Description':'Approved Ubuntu 24.04 x86 image; verify Free plan eligibility'},
           'InstanceType':{'Type':'String','Default':'t3.small','AllowedValues':['t3.small'],
                           'Description':'Free-plan candidate. t3.large is excluded pending explicit Paid-plan review.'},
           'CourtListenerArn':{'Type':'String','Description':'Existing secret ARN; secret value never in template'},
           'ControllerCodeBucket':{'Type':'String'},'ControllerCodeKey':{'Type':'String'},
           'ReleaseBucket':{'Type':'String'},'ReleaseKey':{'Type':'String'},'ReleaseSHA256':{'Type':'String','AllowedPattern':'[a-f0-9]{64}'},
       },'Resources':{},'Outputs':{}}
    r=t['Resources']
    r['Artifacts']={'Type':'AWS::S3::Bucket','DeletionPolicy':'Retain','UpdateReplacePolicy':'Retain','Properties':{
        'BucketEncryption':{'ServerSideEncryptionConfiguration':[{'ServerSideEncryptionByDefault':{'SSEAlgorithm':'AES256'}}]},
        'VersioningConfiguration':{'Status':'Enabled'},
        'OwnershipControls':{'Rules':[{'ObjectOwnership':'BucketOwnerEnforced'}]},
        'PublicAccessBlockConfiguration':{'BlockPublicAcls':True,'BlockPublicPolicy':True,'IgnorePublicAcls':True,'RestrictPublicBuckets':True},
        'Tags':[{'Key':'Project','Value':'ClaimEngine'}]}}
    r['BucketTLS']={'Type':'AWS::S3::BucketPolicy','Properties':{'Bucket':ref('Artifacts'),'PolicyDocument':{'Version':'2012-10-17','Statement':[
        {'Effect':'Deny','Principal':'*','Action':'s3:*','Resource':[get('Artifacts','Arn'),sub('${Artifacts.Arn}/*')],
         'Condition':{'Bool':{'aws:SecureTransport':'false'}}}]}}}
    r['Alerts']={'Type':'AWS::SNS::Topic'} # No email subscription until decision.
    r['DLQ']={'Type':'AWS::SQS::Queue','Properties':{'MessageRetentionPeriod':1209600,'SqsManagedSseEnabled':True}}
    r['WorkerRole']=role('ec2.amazonaws.com',[
        allow(['secretsmanager:GetSecretValue'],ref('CourtListenerArn')),
        allow(['s3:ListBucket','s3:ListBucketVersions'],get('Artifacts','Arn')),
        allow(['s3:GetObject'],sub('${Artifacts.Arn}/*')),
        allow(['s3:GetObjectVersion'],sub('${Artifacts.Arn}/checkpoints/*')),
        allow(['s3:PutObject'],[sub('${Artifacts.Arn}/checkpoints/*'),sub('${Artifacts.Arn}/reports/*'),sub('${Artifacts.Arn}/control/heartbeat.json')]),
        allow(['s3:GetObject'],sub('arn:${AWS::Partition}:s3:::${ReleaseBucket}/${ReleaseKey}')),
        allow(['ssm:UpdateInstanceInformation','ssmmessages:CreateControlChannel','ssmmessages:CreateDataChannel',
               'ssmmessages:OpenControlChannel','ssmmessages:OpenDataChannel'],'*')])
    r['Profile']={'Type':'AWS::IAM::InstanceProfile','Properties':{'Roles':[ref('WorkerRole')]}}
    r['SecurityGroup']={'Type':'AWS::EC2::SecurityGroup','Properties':{'GroupDescription':'No inbound; outbound HTTPS only','VpcId':ref('VpcId'),
         'SecurityGroupEgress':[{'IpProtocol':'tcp','FromPort':443,'ToPort':443,'CidrIp':'0.0.0.0/0'}]}}
    # Pin prebuilt release; boot script installs nothing from package registries. Dedicated reviewed
    # AMI must already contain python/poppler/tesseract/awscli/SSM and formatted data volume setup.
    userdata='''#!/bin/bash
set -euo pipefail
trap 'shutdown -h now' EXIT
install -d -m 0755 /opt/claim-engine /etc/claim-engine
aws s3api get-object --bucket '${ReleaseBucket}' --key '${ReleaseKey}' /tmp/release.tar >/dev/null
printf '%s  %s\\n' '${ReleaseSHA256}' /tmp/release.tar | sha256sum -c -
tar --no-same-owner -xf /tmp/release.tar -C /opt/claim-engine
install -m 0644 /opt/claim-engine/deployment/claim-engine-worker.service /etc/systemd/system/
install -o root -g claim-engine -m 0640 /opt/claim-engine/deployment/worker-config.json /etc/claim-engine/
# No APPROVED marker, no enable/start of the service, no acquisition.
systemctl daemon-reload
'''
    r['Worker']={'Type':'AWS::EC2::Instance','DeletionPolicy':'Retain','UpdateReplacePolicy':'Retain','Properties':{
        'ImageId':ref('AmiId'),'InstanceType':ref('InstanceType'),'IamInstanceProfile':ref('Profile'),
        'CreditSpecification':{'CPUCredits':'standard'},'InstanceInitiatedShutdownBehavior':'stop',
        'MetadataOptions':{'HttpTokens':'required','HttpEndpoint':'enabled'},
        'NetworkInterfaces':[{'DeviceIndex':'0','AssociatePublicIpAddress':True,'SubnetId':ref('SubnetId'),'GroupSet':[ref('SecurityGroup')]}],
        'BlockDeviceMappings':[{'DeviceName':'/dev/sda1','Ebs':{'Encrypted':True,'VolumeType':'gp3','VolumeSize':20,'DeleteOnTermination':False}},
                               {'DeviceName':'/dev/sdf','Ebs':{'Encrypted':True,'VolumeType':'gp3','VolumeSize':50,'DeleteOnTermination':False}}],
        'UserData':{'Fn::Base64':sub(userdata)},'Tags':[{'Key':'Project','Value':'ClaimEngine'}]}}
    r['ControlRole']=role('lambda.amazonaws.com',[
        allow(['ec2:DescribeInstances'],'*'),allow(['ec2:StartInstances','ec2:StopInstances'],sub('arn:${AWS::Partition}:ec2:${AWS::Region}:${AWS::AccountId}:instance/${Worker}')),
        allow(['s3:ListBucket'],get('Artifacts','Arn')),
        allow(['s3:GetObject'],[sub('${Artifacts.Arn}/control/*'),sub('${Artifacts.Arn}/reports/*')]),
        allow(['s3:PutObject'],sub('${Artifacts.Arn}/control/*')),
        allow(['sns:Publish'],ref('Alerts')),allow(['logs:CreateLogStream','logs:PutLogEvents'],sub('arn:${AWS::Partition}:logs:${AWS::Region}:${AWS::AccountId}:log-group:/aws/lambda/claim-engine-controller:*'))])
    r['Controller']={'Type':'AWS::Lambda::Function','Properties':{'FunctionName':'claim-engine-controller','Runtime':'python3.12','Handler':'controller.lambda_handler',
        'Role':get('ControlRole','Arn'),'Timeout':60,'MemorySize':128,'ReservedConcurrentExecutions':1,
        'Code':{'S3Bucket':ref('ControllerCodeBucket'),'S3Key':ref('ControllerCodeKey')},
        'Environment':{'Variables':{'BUCKET':ref('Artifacts'),'INSTANCE':ref('Worker'),'TOPIC':ref('Alerts'),'READY':'false'}}}}
    r['ControlLogs']={'Type':'AWS::Logs::LogGroup','Properties':{'LogGroupName':'/aws/lambda/claim-engine-controller','RetentionInDays':14}}
    r['SchedulerRole']=role('scheduler.amazonaws.com',[allow(['lambda:InvokeFunction'],get('Controller','Arn')),allow(['sqs:SendMessage'],get('DLQ','Arn'))])
    for name,action,expression in [('Start','start','cron(0 22 * * ? *)'),('Stop','cutoff','cron(0 6 * * ? *)'),
                                    ('Morning','morning','cron(0 7 * * ? *)'),('Watchdog','watchdog','rate(5 minutes)')]:
        r[name+'Schedule']={'Type':'AWS::Scheduler::Schedule','Properties':{'State':'DISABLED','ScheduleExpression':expression,
            'ScheduleExpressionTimezone':'America/Los_Angeles','FlexibleTimeWindow':{'Mode':'OFF'},
            'Target':{'Arn':get('Controller','Arn'),'RoleArn':get('SchedulerRole','Arn'),'Input':json.dumps({'action':action}),
                      'DeadLetterConfig':{'Arn':get('DLQ','Arn')},'RetryPolicy':{'MaximumEventAgeInSeconds':60,'MaximumRetryAttempts':0}}}}
    for name,namespace,metric,dimensions in [('ControllerErrors','AWS/Lambda','Errors',[{'Name':'FunctionName','Value':ref('Controller')}]),
            ('SchedulerDLQ','AWS/SQS','ApproximateNumberOfMessagesVisible',[{'Name':'QueueName','Value':get('DLQ','QueueName')}])]:
        r[name]={'Type':'AWS::CloudWatch::Alarm','Properties':{'Namespace':namespace,'MetricName':metric,'Dimensions':dimensions,
             'Statistic':'Sum' if name=='ControllerErrors' else 'Maximum','Period':300,'EvaluationPeriods':1,
             'Threshold':1,'ComparisonOperator':'GreaterThanOrEqualToThreshold','AlarmActions':[ref('Alerts')],'TreatMissingData':'notBreaching'}}
    t['Outputs']={'WorkerId':{'Value':ref('Worker')},'ArtifactsBucket':{'Value':ref('Artifacts')},'AlertTopic':{'Value':ref('Alerts')}}
    return t

if __name__=='__main__':
    Path(__file__).with_name('worker-stack.json').write_text(json.dumps(template(),indent=2)+'\n')
