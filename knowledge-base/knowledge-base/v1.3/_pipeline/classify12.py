# -*- coding: utf-8 -*-
"""v1.3 - 12-type statement classifier. Extends the tightened v1.2.1 classifier (classify11) with the
CARRIER_ENGINEER_OPINION vs INDEPENDENT_ENGINEER_OPINION split required by the directive. Honesty
(Phase 8): speaker is NOT inferred from the document's filing party - an engineer opinion whose retaining
party cannot be determined from the TEXT or the document CATEGORY stays ENGINEER_OPINION_UNSPECIFIED,
never guessed carrier/independent. All v1.2.1 guards kept (prayer!=outcome, caption!=finding,
policy!=carrier, disclaimer!=engineer, breach=allegation, pleading-ref!=policy)."""
import re
CONTAM=re.compile(r'national park|cultural (landscape|resources)|natural resources|reflecting pool|\bspecies\b|clean water act|code of federal regulations',re.I)
DEPO=re.compile(r'(^|\s)[QA]\.\s|\bdeposition (of|transcript|testimony)|examination by (mr|ms|mrs|counsel|the)|page \d+,? line \d+|certified (court )?reporter|\bcross-examination\b',re.I)
# attorney/correspondence/header noise (Phase 8: never a substantive proposition)
NOISE=re.compile(r'^\s*(re:|cc:|bcc:|from:|to:|sent:|subject:|dear |sincerely|very truly yours|attorney for|counsel for|law offices? of|\d+ [a-z].* (street|avenue|suite|blvd|boulevard)|p\.?o\.? box|esquire|\besq\b|bar no\.?|tel(ephone)?:|fax:|email:)',re.I)
PRAYER=re.compile(r'wherefore|pray[s]? (for|that)|respectfully (request|move|pray)|demand[s]? judgment|seek[s]? (a )?judgment|(enter|grant|award|issue)[a-z ]{0,20}(judgment|damages|relief|verdict) (in favor|for|against)|request[s]? that (this|the) court',re.I)
OUTCOME=re.compile(r'judgment (was |is hereby )?entered|the court entered (final )?judgment|jury (returned|rendered) (a )?verdict|(case|action|complaint|matter) (was|is hereby) dismissed|(was|were) (voluntarily )?dismissed with prejudice|stipulation of dismissal (was |is )?(filed|entered)|notice of settlement (was |is )?filed|consent judgment (was |is )?entered|parties (have )?settled|settlement (was reached|agreement was)|appraisal award (was )?(entered|issued|rendered)',re.I)
COND=re.compile(r'\bif (the|this) court\b|\bshould the court\b|\bin the event\b|until judgment|that the court (declare|determine|enter|award|grant|order|find)|request[s]? that (this|the) court',re.I)
COURT_FIND=re.compile(r'\bthe court\b[^.]{0,40}(found|finds|concluded|concludes|held|holds|determined|determines|is persuaded|ruled)|\bwe (affirm|reverse|vacate|remand)\b|we (hold|conclude) that[^.]{0,60}(statute|law|claim|evidence|insurer|insured|policy|coverage|court|plaintiff|defendant)',re.I)
COURT_PROC=re.compile(r'it is (hereby )?ordered|order (granting|denying)|motion (is )?(granted|denied)|report and recommendation|magistrate judge (recommend|find)|sustained|overruled',re.I)
BREACH=re.compile(r'(breach|failed|failing|refus\w+|wrongful\w*|unreasonabl\w*|in bad faith) [^.]{0,40}(policy|pay|benefits|claim|cover)|(breached|violated) the (policy|contract|terms)',re.I)
PLEAD_REF=re.compile(r'attached hereto|a (true )?copy of|exhibit "?[a-z]"?|as (set forth|alleged) (above|herein)|is attached',re.I)
POLICY=re.compile(r'\b[A-Z][A-Za-z ]{2,30}\bmeans (direct )?(physical )?loss or (physical )?damage|means direct (physical )?loss|this (extension|exclusion|additional coverage|provision|endorsement|limitation|coverage|insurance) (applies|does not apply|is amended|means)|the most we will pay|limit of (insurance|liability)|we will pay (the amount|up to|for|no more)|up to \$[\d,]+|\bwe will not pay\b|this peril does not include|covered cause of loss\b|actual cash value means|replacement cost (basis|value means)|you will be required to pay|perils insured against|\bwe cover\b|we do not cover|loss settlement',re.I)
ESTIMATE=re.compile(r'xactimate|\bRCV\b|\bACV\b|replacement cost value|actual cash value|line item|overhead and profit|unit (cost|price)|\$[\d,]+\.\d{2}|depreciation|labor (and|&) material|square (feet|footage)|linear feet|per (sf|lf|sq)',re.I)
INDIRECT=re.compile(r'\b(defendant|insurer|carrier|the company)\b[^.]{0,40}(issued|relied|asserted|claimed|stated|denied|determined|concluded|alleged|took the position)[^.]{0,30}(that|letter|report|asserting|a (coverage )?denial)|according to (the )?(defendant|insurer|carrier)',re.I)
ALLEG=re.compile(r'\bplaintiff[s]?\b[^.]{0,55}(alleg|aver|contend|maintain|assert|seek|suffer|is entitled|made themselves|fully cooperated|demand|repeats and realleges|claim[s]? that)|upon information and belief|at all times[^.]{0,25}(plaintiff|material)|\bdefendant (failed|breached|refused|is liable|wrongful|bad.?faith)',re.I)
DISCLAIM=re.compile(r'(not|does not)[^.]{0,40}(constitut|constru|provid)[^.]{0,30}(professional )?engineering (service|analysis|opinion)|for informational purposes|no (engineering )?opinion is (offered|rendered|expressed)|is designated as (a )?(retained )?expert|expected to testify|pursuant to fed',re.I)
ENGINEER=re.compile(r'it is (our|my) (professional |technical )?opinion|to a reasonable degree of (engineering|scientific) (certainty|probability)|(our|the) (engineering )?(analysis|investigation|inspection|examination)[^.]{0,45}(determin|conclud|reveal|found|indicat)|(we|[A-Z][a-z]+ (Engineering|Forensics|Consulting))[^.]{0,22}(determined|concluded|opine)|forensic engineer|professional engineer',re.I)
EXPERT=re.compile(r'(meteorolog|roofing (consultant|expert)|general contractor|public adjuster)[^.]{0,40}(opine|conclud|determin|found|state)|expert (opinion|report|witness)',re.I)
CARRIER=re.compile(r'no (functional|covered|storm|wind|hail|hurricane) damage|wear and tear|deterioration|cosmetic|pre-?existing|the (claim|loss) (is|was) (denied|not covered)|coverage (is|was) (denied|declined)|we (are|have) den|underwriting|adjuster|the cause of (the )?(loss|damage) (is|was|appears)|is (cosmetic|not functional)|(damage|loss) (was|is) (attributable to|caused by|the result of) (wear|age|deterioration|maintenance|long-term)',re.I)
INSPECT=re.compile(r'(we|it was) (observed|noted|found|documented)|photograph[s]? \d+|figure \d+|visible (damage|evidence|signs)|upon inspection|site (visit|inspection) (revealed|noted)|measured|moisture (reading|content)|(observed|noted) (granule loss|mat fracture|spatter|cracking|staining|soot|char|corrosion)',re.I)
OTHERFACT=re.compile(r'date of loss|the (property|dwelling|building) (is|was) located|the policy (was )?(in (full )?force|issued)|on (or about )?\w+ \d{1,2}, \d{4}|the insured (is|owns)',re.I)
# retaining-party cues for the engineer split (from the TEXT, not the filing party)
CARRIER_RETAIN=re.compile(r'retained by[^.]{0,30}(insurer|carrier|defendant|[A-Z][a-z]+ Insurance|[A-Z][a-z]+ Mutual)|on behalf of[^.]{0,25}(the )?(insurer|carrier|defendant)|at the request of[^.]{0,25}(the )?(insurer|carrier|defendant)|(insurer|carrier|defendant)(?:’s|\'s)? (retained )?engineer',re.I)
INDEP_RETAIN=re.compile(r'retained by[^.]{0,30}(plaintiff|insured|policyholder|homeowner|claimant)|on behalf of[^.]{0,25}(the )?(plaintiff|insured|policyholder|homeowner)|(plaintiff|insured|policyholder|homeowner)(?:’s|\'s)? (retained )?(engineer|expert)|independent (engineer|engineering)',re.I)
SUBSTANTIVE={'CARRIER_STATEMENT','CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED','POLICYHOLDER_ALLEGATION','EXPERT_OPINION','INSPECTION_OBSERVATION','ESTIMATE_FINDING','POLICY_LANGUAGE','COURT_FINDING','COURT_PROCEDURAL_RULING','DOCUMENTED_OUTCOME','OTHER_SOURCE_FACT'}
def engineer_split(s, category_folder=''):
    """category_folder is a weak prior from the doc description (never the filing party)."""
    if CARRIER_RETAIN.search(s): return 'CARRIER_ENGINEER_OPINION'
    if INDEP_RETAIN.search(s): return 'INDEPENDENT_ENGINEER_OPINION'
    return 'ENGINEER_OPINION_UNSPECIFIED'
def classify(s, category_folder=''):
    s2=s.strip()
    if len(s2)<25: return 'SKIP'
    if CONTAM.search(s2) or DEPO.search(s2): return 'SKIP'
    if NOISE.search(s2): return 'SKIP'
    if PRAYER.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if OUTCOME.search(s2) and not COND.search(s2): return 'DOCUMENTED_OUTCOME'
    if COURT_FIND.search(s2) and not COND.search(s2): return 'COURT_FINDING'
    if COURT_PROC.search(s2): return 'COURT_PROCEDURAL_RULING'
    if BREACH.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if POLICY.search(s2) and not PLEAD_REF.search(s2): return 'POLICY_LANGUAGE'
    if ESTIMATE.search(s2): return 'ESTIMATE_FINDING'
    if INDIRECT.search(s2) or ALLEG.search(s2): return 'POLICYHOLDER_ALLEGATION'
    if ENGINEER.search(s2) and not DISCLAIM.search(s2): return engineer_split(s2,category_folder)
    if EXPERT.search(s2): return 'EXPERT_OPINION'
    if CARRIER.search(s2): return 'CARRIER_STATEMENT'
    if INSPECT.search(s2): return 'INSPECTION_OBSERVATION'
    if PLEAD_REF.search(s2) or OTHERFACT.search(s2): return 'OTHER_SOURCE_FACT'
    return 'SKIP'
MECH=[('roof_wind_hail',r'\broof\b|shingle|\bhail\b|\bwind\b|storm|uplift|membrane|tpo|flashing'),
 ('fire_smoke',r'\bfire\b|smoke|soot|char|burn|flame|combust'),
 ('water_plumbing',r'water|plumb|pipe|leak|moistur|saturat|sewer|drain|freez|discharge|seepage|supply line'),
 ('structural_foundation',r'foundation|settl|structural|movement|\bcrack|soil|footing|slab|heave|differential'),
 ('commercial_bi',r'business interruption|period of restoration|lost (income|rents|profits)|extra expense|continuing expense')]
def mech_of(text, fallback='other_losses'):
    best=(fallback,0)
    for m,pat in MECH:
        n=len(re.findall(pat,text,re.I))
        if n>best[1]: best=(m,n)
    return best[0]
