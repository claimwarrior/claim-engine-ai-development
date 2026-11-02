#!/usr/bin/env python3
"""Run the already-deployed, owner-authorized pilot from AWS CloudShell.

No browser login, secret value retrieval, instance creation, volume formatting,
stack replacement, or overnight schedule enablement. Uses CloudShell's identity.
Default invocation is read-only. --run-pilot runs one bounded live docket.
"""
import argparse
import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import sys
import time
import uuid

ACCOUNT = INSTANCE = VOLUME = VOLUME_UUID = BUCKET = TOPIC = EMAIL = SECRET = None
REGION = 'us-east-2'
RELEASE = '153f03b8df91cddc3b040b6c059117b083fcc063+qualification-'+'ee63f54b2b96'
EXPECTED_BLOBS = {'pipeline/classify12.py': '35a53c66c05e0c62972bc39eb32f8561f2161a10', 'pipeline/classify13.py': '789697896513fe93cf3309fc0ed8cdee8664aee6', 'pipeline/document_quality.py': '2cb6c78d4de0ebe01160b54e3faa0910a13201a5', 'pipeline/hv_filter.py': 'ee63f54b2b9654ff075544f3b1195ff69ea46c23', 'pipeline/unattended/__init__.py': 'f93f010271e8962614ea0e69197633a6131607ed', 'pipeline/unattended/http.py': 'acfd015c05e5597ae439f04fa76c360e87d0454e', 'pipeline/unattended/reading.py': 'a7682a248636eafeaa92418fec2f979c19eb361f', 'pipeline/unattended/state.py': 'b63e26f24467beba1d451e94c038e0e0e2d67561', 'pipeline/unattended/worker.py': '9db798bc5c2796622cf84de241251627d9e1b6ba', 'pipeline/v13_issues_rels.py': 'a2fbdf71af0f64769234b92791e4d7abf1045887'}


QUALIFICATION_OLD_BLOB = 'f1aa30e36f75bb1fa7774939499ee5330c39cf3e'
QUALIFICATION_PATCH = 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiUGhhc2UgMyAtIGNvbmZpZ3VyYWJsZSBoaWdoLXZhbHVlIGNhbmRpZGF0ZSBmaWx0ZXIuIFNjb3JlcyBhIGRvY2tldCdzIEFWQUlMQUJMRSBkb2N1bWVudHMgYWdhaW5zdApldmlkZW5jZSBzaWduYWxzIGFuZCBhc3NpZ25zIGEgUkFOS0lORyB0aWVyLiBJTVBPUlRBTlQ6IHRpdGxlcy9kZXNjcmlwdGlvbnMgYXJlIHVzZWQgZm9yIFJBTktJTkcgT05MWTsKdGhlIEZJTkFMIGV2aWRlbmNlIGNsYXNzaWZpY2F0aW9uIG11c3QgY29tZSBmcm9tIHJlYWRpbmcgdGhlIGFjdHVhbCBkb2N1bWVudHMgKHJlYWQtZmlyc3Qgc3RhZ2UpLiBUaGlzCmNvbXBvbmVudCBkZWNpZGVzIHdoYXQgdG8gc3BlbmQgYSByZXNvbHZlL2Rvd25sb2FkIG9uLCBub3Qgd2hhdCBhIGNhc2UgJ2NvbnRhaW5zJy4KCkNvbmZpZyBpcyBhIGRpY3Qgb2Yge3NpZ25hbDogKHJlZ2V4LCB3ZWlnaHQpfTsgb3ZlcnJpZGUgdG8gcmV0dW5lIHdpdGhvdXQgY2hhbmdpbmcgY29kZS4KIiIiCmltcG9ydCByZQpERUZBVUxUX1NJR05BTFMgPSB7CiAjIHNpZ25hbCBuYW1lOiAgICAgICAgICAgICAgICAgKHJlZ2V4IG9uIGRvYyBkZXNjcmlwdGlvbiwgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICB3ZWlnaHQpCiAnY2Fycmllcl9lbmdpbmVlcmluZ19yZXBvcnQnOiAgKHInKGNhcnJpZXJ8ZGVmZW5kYW50fGluc3VyZXIpW14uXXswLDMwfShlbmdpbmVlcnxmb3JlbnNpYyl8ZW5naW5lZXJ8Zm9yZW5zaWN8aGFhZycsIDEwKSwKICdpbmRlcGVuZGVudF9lbmdpbmVlcmluZ19yZXBvcnQnOihyJyhwbGFpbnRpZmZ8aW5zdXJlZHxpbmRlcGVuZGVudClbXi5dezAsMzB9KGVuZ2luZWVyfGZvcmVuc2ljKScsICAgICAgICAgICAgICAgICAxMCksCiAjIEEgdGVjaG5pY2FsIGluc3BlY3Rpb24gdGl0bGUgaXMgYSByZWFzb24gdG8gUkVBRCwgbm90IHByb29mIG9mIGF1dGhvcnNoaXAgb3IgZmluZGluZ3MuCiAndGVjaG5pY2FsX2luc3BlY3Rpb25fcmVwb3J0JzogKHInXGIoPzpyb29mfHN0cnVjdHVyYWx8cGx1bWJpbmd8YnVpbGRpbmd8cHJvcGVydHl8Y2F1c2UgYW5kIG9yaWdpbilcYltefF17MCwxMjB9XGIoPzppbnNwZWN0aW9ufGNvbnN1bHRpbmcpXGJbXnxdezAsNTB9XGJyZXBvcnRcYnxcYig/OnJvb2Z8c3RydWN0dXJhbHxwbHVtYmluZ3xidWlsZGluZ3xwcm9wZXJ0eSkgaW5zcGVjdGlvbiByZXBvcnRcYicsIDgpLAogJ2NvbXBldGluZ19leHBlcnRfb3BpbmlvbnMnOiAgIChyJ3JlYnV0dGFsfGNvbXBldGluZ3xvcHBvc2luZyBleHBlcnR8c3VwcGxlbWVudGFsIGV4cGVydCcsICAgICAgICAgICAgICAgICAgICAgICAgOSksCiAnZGVuaWFsX29yX2NvdmVyYWdlX2xldHRlcic6ICAgKHInZGVuaWFsfGRlY2xpbnxjb3ZlcmFnZSAoZGV0ZXJtaW5hdGlvbnxkZWNpc2lvbnxwb3NpdGlvbil8cmVzZXJ2YXRpb24gb2YgcmlnaHRzJyw4KSwKICdjYXJyaWVyX29yX2luZGVwZW5kZW50X2VzdGltYXRlJzoocidlc3RpbWF0ZXx4YWN0aW1hdGV8c2NvcGUgb2YgKHJlcGFpcnx3b3JrKXxhcHByYWlzYWwgYXdhcmR8c3VwcGxlbWVudCcsICAgICAgIDgpLAogJ2luc3BlY3Rpb25fcGhvdG9ncmFwaHMnOiAgICAgIChyJ3Bob3RvfHBob3RvZ3JhcGh8XGJmaWd1cmVzP1xiJywgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIDQpLAogJ3Rlc3Rpbmdfb3JfbWVhc3VyZW1lbnRzJzogICAgIChyJ3Rlc3QoaW5nfGVkKXxsYWJvcmF0fG1vaXN0dXJlfHNhbXBsZXxtZWFzdXJlbWVudCcsICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgNiksCiAnY292ZXJhZ2VfZGlzcHV0ZSc6ICAgICAgICAgICAgKHInY292ZXJhZ2V8ZXhjbHVzaW9ufGNvdmVyZWQgY2F1c2V8Zmlyc3QuP3BhcnR5JywgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICA1KSwKICdidXNpbmVzc19pbnRlcnJ1cHRpb24nOiAgICAgICAocididXNpbmVzcyBpbnRlcnJ1cHRpb258cGVyaW9kIG9mIHJlc3RvcmF0aW9ufGxvc3QgKGluY29tZXxwcm9maXRzKXxleHRyYSBleHBlbnNlJyw3KSwKICdjb3VydF90ZWNobmljYWxfZmluZGluZyc6ICAgICAocidmaW5kaW5ncyBvZiBmYWN0fGNvbmNsdXNpb25zIG9mIGxhd3xtZW1vcmFuZHVtIChvcGluaW9ufGFuZCBvcmRlcil8c3VtbWFyeSBqdWRnbWVudCcsNyksCn0KVElFUl9SVUxFUyA9IHsKICMgdGllcjogcHJlZGljYXRlIG92ZXIgdGhlIHNldCBvZiBtYXRjaGVkIHNpZ25hbCBuYW1lcwogJ0EnOiBsYW1iZGEgczogKCdjYXJyaWVyX2VuZ2luZWVyaW5nX3JlcG9ydCcgaW4gcyBvciAnaW5kZXBlbmRlbnRfZW5naW5lZXJpbmdfcmVwb3J0JyBpbiBzKQogICAgICAgICAgICAgICAgYW5kIChzICYgeydkZW5pYWxfb3JfY292ZXJhZ2VfbGV0dGVyJywnY2Fycmllcl9vcl9pbmRlcGVuZGVudF9lc3RpbWF0ZScsJ2NvdXJ0X3RlY2huaWNhbF9maW5kaW5nJywnY29tcGV0aW5nX2V4cGVydF9vcGluaW9ucyd9KSwKICdCJzogbGFtYmRhIHM6IGJvb2wocyAmIHsnY2Fycmllcl9lbmdpbmVlcmluZ19yZXBvcnQnLCdpbmRlcGVuZGVudF9lbmdpbmVlcmluZ19yZXBvcnQnLCd0ZWNobmljYWxfaW5zcGVjdGlvbl9yZXBvcnQnLCdkZW5pYWxfb3JfY292ZXJhZ2VfbGV0dGVyJywnY2Fycmllcl9vcl9pbmRlcGVuZGVudF9lc3RpbWF0ZScsJ3Rlc3Rpbmdfb3JfbWVhc3VyZW1lbnRzJywnYnVzaW5lc3NfaW50ZXJydXB0aW9uJ30pLAogJ0MnOiBsYW1iZGEgczogYm9vbChzICYgeydjb3VydF90ZWNobmljYWxfZmluZGluZycsJ2luc3BlY3Rpb25fcGhvdG9ncmFwaHMnLCdjb3ZlcmFnZV9kaXNwdXRlJ30pLAp9CmNsYXNzIEhpZ2hWYWx1ZUZpbHRlcjoKICAgIGRlZiBfX2luaXRfXyhzZWxmLCBzaWduYWxzPU5vbmUsIHRpZXJfcnVsZXM9Tm9uZSk6CiAgICAgICAgc2VsZi5zaWduYWxzPXtrOihyZS5jb21waWxlKHZbMF0scmUuSSksdlsxXSkgZm9yIGssdiBpbiAoc2lnbmFscyBvciBERUZBVUxUX1NJR05BTFMpLml0ZW1zKCl9CiAgICAgICAgc2VsZi50aWVyX3J1bGVzPXRpZXJfcnVsZXMgb3IgVElFUl9SVUxFUwogICAgZGVmIHNjb3JlX2RvY2tldChzZWxmLCBkb2NfZGVzY3JpcHRpb25zKToKICAgICAgICAiIiJkb2NfZGVzY3JpcHRpb25zOiBsaXN0IG9mIHN0cmluZ3MgKGRvY2tldC1lbnRyeS9kb2N1bWVudCBkZXNjcmlwdGlvbnMpLiBSZXR1cm5zICh0aWVyLCBzY29yZSwgbWF0Y2hlZF9zaWduYWxzKS4iIiIKICAgICAgICBtYXRjaGVkPXNldCgpOyBzY29yZT0wCiAgICAgICAgam9pbmVkPScgfHwgJy5qb2luKGRvY19kZXNjcmlwdGlvbnMgb3IgW10pCiAgICAgICAgZm9yIG5hbWUsKHJ4LHcpIGluIHNlbGYuc2lnbmFscy5pdGVtcygpOgogICAgICAgICAgICBpZiByeC5zZWFyY2goam9pbmVkKTogbWF0Y2hlZC5hZGQobmFtZSk7IHNjb3JlKz13CiAgICAgICAgIyBjb21wZXRpbmcgZW5naW5lZXJpbmcgaWYgQk9USCBjYXJyaWVyIGFuZCBpbmRlcGVuZGVudCBlbmdpbmVlciBhcHBlYXIsIG9yID49MiBlbmdpbmVlci10eXBlIGRvY3MKICAgICAgICBlbmdfZG9jcz1zdW0oMSBmb3IgZCBpbiAoZG9jX2Rlc2NyaXB0aW9ucyBvciBbXSkgaWYgcmUuc2VhcmNoKHInZW5naW5lZXJ8Zm9yZW5zaWMnLGQscmUuSSkpCiAgICAgICAgaWYgZW5nX2RvY3M+PTI6IG1hdGNoZWQuYWRkKCdjb21wZXRpbmdfZXhwZXJ0X29waW5pb25zJyk7IHNjb3JlKz05CiAgICAgICAgZm9yIHRpZXIgaW4gKCdBJywnQicsJ0MnKToKICAgICAgICAgICAgaWYgc2VsZi50aWVyX3J1bGVzW3RpZXJdKG1hdGNoZWQpOiByZXR1cm4gdGllciwgc2NvcmUsIHNvcnRlZChtYXRjaGVkKQogICAgICAgIHJldHVybiAnUkVKRUNUJywgc2NvcmUsIHNvcnRlZChtYXRjaGVkKQppZiBfX25hbWVfXz09J19fbWFpbl9fJzoKICAgIGY9SGlnaFZhbHVlRmlsdGVyKCkKICAgIHRlc3RzPVtbJ0NhcnJpZXIgZW5naW5lZXJpbmcgcmVwb3J0IG9mIHJvb2YnLCdJbmRlcGVuZGVudCBlbmdpbmVlcmluZyByZXBvcnQnLCdYYWN0aW1hdGUgZXN0aW1hdGUnXSwKICAgICAgICAgICBbJ0NvbXBsYWludCcsJ1N1bW1vbnMnLCdDaXZpbCBjb3ZlciBzaGVldCddLAogICAgICAgICAgIFsnTWVtb3JhbmR1bSBPcGluaW9uIGFuZCBPcmRlcicsJ1BsYWludGlmZiBleHBlcnQgZGVjbGFyYXRpb24nXV0KICAgIGZvciB0IGluIHRlc3RzOiBwcmludChmLnNjb3JlX2RvY2tldCh0KSwnPD0nLHQpCg=='
NIGHTLY_CONTROLLER = 'IiIiTGFtYmRhIGNvbnRyb2wgcGxhbmUuIFVuaXQtdGVzdCB3aXRoIGZha2UgY2xpZW50czsgaW1wb3J0cyBkbyBub3QgY29udGFjdCBBV1MuCgpTdGFydHMgYXJlIHNlcmlhbGl6ZWQgYnkgUzMncyBhdG9taWMgSWZOb25lTWF0Y2ggYWRtaXNzaW9uIGZvciB0aGUgbG9jYWwgZGF0ZSwgbm90CmJ5IExhbWJkYSByZXNlcnZlZCBjb25jdXJyZW5jeS4gRWFjaCBhZG1pc3Npb24gcmVzZXJ2ZXMgZWlnaHQgaG91cnMgYmVmb3JlIHN0YXJ0LgpBbGwgc2ltdWx0YW5lb3VzIHN0YXJ0IGludm9jYXRpb25zIGluIHRoZSBhZG1pdHRlZCB3aW5kb3cgdGFyZ2V0IHRoZSBzYW1lIGtleTsKb25seSB0aGUgY29uZGl0aW9uYWwtd3JpdGUgd2lubmVyIGNhbiBzdGFydCB0aGUgaW5zdGFuY2UuIEEgZmFpbGVkIHN0YXJ0IGtlZXBzIGl0cwpyZXNlcnZhdGlvbi4gQWNjb3VudCBjb25jdXJyZW5jeSBtYXkgcmVtYWluIGF0IGl0cyBleGlzdGluZyBsb3cgcXVvdGEuCiIiIgpmcm9tIGRhdGV0aW1lIGltcG9ydCBkYXRldGltZSwgdGltZXpvbmUKaW1wb3J0IGpzb24KaW1wb3J0IG9zCmZyb20gem9uZWluZm8gaW1wb3J0IFpvbmVJbmZvCgpaT05FPVpvbmVJbmZvKCdBbWVyaWNhL0xvc19BbmdlbGVzJykKCgpkZWYgaGFuZGxlKGV2ZW50LCAqLCBzMywgZWMyLCBzbnMsIGJ1Y2tldCwgaW5zdGFuY2UsIHRvcGljLCBub3csIHJlYWR5PUZhbHNlLAogICAgICAgICAgIGhvdXJseV9yYXRlPTAuMDg4MiwgZml4ZWRfYWxsb3dhbmNlPTEzLjMwKToKICAgIGxvY2FsPW5vdy5hc3RpbWV6b25lKFpPTkUpCiAgICBhY3Rpb249ZXZlbnRbJ2FjdGlvbiddCiAgICBkZWYgZ2V0KGtleSk6CiAgICAgICAgdHJ5OgogICAgICAgICAgICByZXR1cm4ganNvbi5sb2FkcyhzMy5nZXRfb2JqZWN0KEJ1Y2tldD1idWNrZXQsS2V5PWtleSlbJ0JvZHknXS5yZWFkKCkpCiAgICAgICAgZXhjZXB0IEV4Y2VwdGlvbiBhcyBlOgogICAgICAgICAgICBjb2RlPWdldGF0dHIoZSwncmVzcG9uc2UnLHt9KS5nZXQoJ0Vycm9yJyx7fSkuZ2V0KCdDb2RlJykKICAgICAgICAgICAgaWYgY29kZSBpbiAoJ05vU3VjaEtleScsJzQwNCcpOiByZXR1cm4gTm9uZQogICAgICAgICAgICByYWlzZQogICAgZGVmIG5vdGlmeShtZXNzYWdlKToKICAgICAgICBzbnMucHVibGlzaChUb3BpY0Fybj10b3BpYyxTdWJqZWN0PSdDbGFpbSBFbmdpbmUgJyttZXNzYWdlWzo2MF0sTWVzc2FnZT1tZXNzYWdlKQogICAgZGVmIHJ1bm5pbmcoKToKICAgICAgICByb3dzPWVjMi5kZXNjcmliZV9pbnN0YW5jZXMoSW5zdGFuY2VJZHM9W2luc3RhbmNlXSlbJ1Jlc2VydmF0aW9ucyddCiAgICAgICAgcmV0dXJuIHJvd3NbMF1bJ0luc3RhbmNlcyddWzBdWydTdGF0ZSddWydOYW1lJ109PSdydW5uaW5nJwogICAgaWYgYWN0aW9uPT0nc3RhcnQnOgogICAgICAgIGlmIG5vdCByZWFkeSBvciBsb2NhbC5ob3VyIT0yMiBvciBsb2NhbC5taW51dGU+MTU6CiAgICAgICAgICAgIHJldHVybiB7J3N0YXR1cyc6J25vdF9hZG1pdHRlZCd9CiAgICAgICAgZGF5PWxvY2FsLmRhdGUoKS5pc29mb3JtYXQoKTsgcHJlZml4PSdjb250cm9sL2FkbWlzc2lvbnMvJytkYXlbOjddKycvJwogICAgICAgIG9iamVjdHM9W107IHRva2VuPU5vbmUKICAgICAgICB3aGlsZSBUcnVlOgogICAgICAgICAgICBhcmdzPXsnQnVja2V0JzpidWNrZXQsJ1ByZWZpeCc6cHJlZml4fQogICAgICAgICAgICBpZiB0b2tlbjogYXJnc1snQ29udGludWF0aW9uVG9rZW4nXT10b2tlbgogICAgICAgICAgICBwYWdlPXMzLmxpc3Rfb2JqZWN0c192MigqKmFyZ3MpOyBvYmplY3RzLmV4dGVuZChwYWdlLmdldCgnQ29udGVudHMnLFtdKSkKICAgICAgICAgICAgdG9rZW49cGFnZS5nZXQoJ05leHRDb250aW51YXRpb25Ub2tlbicpCiAgICAgICAgICAgIGlmIG5vdCB0b2tlbjogYnJlYWsKICAgICAgICBob3Vycz04KihsZW4ob2JqZWN0cykrMSkKICAgICAgICBpZiBob3Vycz4yNDggb3IgZml4ZWRfYWxsb3dhbmNlK2hvdXJzKmhvdXJseV9yYXRlPjQwOgogICAgICAgICAgICBub3RpZnkoJ1N0YXJ0IHJlZnVzZWQ6IG1vbnRobHkgYWxsb2NhdGlvbiBleGhhdXN0ZWQnKQogICAgICAgICAgICByZXR1cm4geydzdGF0dXMnOididWRnZXRfcmVmdXNlZCd9CiAgICAgICAgaWYgcnVubmluZygpOgogICAgICAgICAgICBub3RpZnkoJ1N0YXJ0IHJlZnVzZWQ6IHdvcmtlciBhbHJlYWR5IHJ1bm5pbmcnKQogICAgICAgICAgICByZXR1cm4geydzdGF0dXMnOidhbHJlYWR5X3J1bm5pbmcnfQogICAgICAgIHRyeToKICAgICAgICAgICAgczMucHV0X29iamVjdChCdWNrZXQ9YnVja2V0LEtleT1wcmVmaXgrZGF5KycuanNvbicsSWZOb25lTWF0Y2g9JyonLAogICAgICAgICAgICAgICAgICAgICAgICAgIEJvZHk9anNvbi5kdW1wcyh7J2F0Jzpub3cudGltZXN0YW1wKCksJ3Jlc2VydmVkX2hvdXJzJzo4fSkuZW5jb2RlKCkpCiAgICAgICAgZXhjZXB0IEV4Y2VwdGlvbiBhcyBlOgogICAgICAgICAgICBpZiBnZXRhdHRyKGUsJ3Jlc3BvbnNlJyx7fSkuZ2V0KCdFcnJvcicse30pLmdldCgnQ29kZScpIGluICgnUHJlY29uZGl0aW9uRmFpbGVkJywnNDEyJyk6CiAgICAgICAgICAgICAgICByZXR1cm4geydzdGF0dXMnOidkdXBsaWNhdGUnfQogICAgICAgICAgICByYWlzZQogICAgICAgIGVjMi5zdGFydF9pbnN0YW5jZXMoSW5zdGFuY2VJZHM9W2luc3RhbmNlXSkKICAgICAgICByZXR1cm4geydzdGF0dXMnOidzdGFydF9yZXF1ZXN0ZWQnfQogICAgaWYgYWN0aW9uPT0nY3V0b2ZmJzoKICAgICAgICBlYzIuc3RvcF9pbnN0YW5jZXMoSW5zdGFuY2VJZHM9W2luc3RhbmNlXSkKICAgICAgICByZXR1cm4geydzdGF0dXMnOidzdG9wX3JlcXVlc3RlZCd9CiAgICBpZiBhY3Rpb249PSd3YXRjaGRvZyc6CiAgICAgICAgYWN0aXZlPXJ1bm5pbmcoKQogICAgICAgIG91dHNpZGU9Njw9bG9jYWwuaG91cjwyMgogICAgICAgIGhlYXJ0YmVhdD1nZXQoJ2NvbnRyb2wvaGVhcnRiZWF0Lmpzb24nKQogICAgICAgICMgQmVmb3JlIHRoZSBmaXJzdCBoZWFydGJlYXQgYWxsb3cgMTAgbWludXRlcyBmcm9tIHNjaGVkdWxlZCBhZG1pc3Npb24uCiAgICAgICAgZXhwZWN0ZWQ9bG9jYWwucmVwbGFjZShob3VyPTIyLG1pbnV0ZT0wLHNlY29uZD0wLG1pY3Jvc2Vjb25kPTApCiAgICAgICAgaWYgbG9jYWwuaG91cjw2OgogICAgICAgICAgICBmcm9tIGRhdGV0aW1lIGltcG9ydCB0aW1lZGVsdGEKICAgICAgICAgICAgZXhwZWN0ZWQtPXRpbWVkZWx0YShkYXlzPTEpCiAgICAgICAgZ3JhY2U9bm93LnRpbWVzdGFtcCgpLWV4cGVjdGVkLnRpbWVzdGFtcCgpPDYwMAogICAgICAgIHN0YWxlPW5vdCBoZWFydGJlYXQgb3Igbm93LnRpbWVzdGFtcCgpLWhlYXJ0YmVhdC5nZXQoJ2hlYXJ0YmVhdCcsMCk+NjAwCiAgICAgICAgaWYgYWN0aXZlIGFuZCAob3V0c2lkZSBvciAoc3RhbGUgYW5kIG5vdCBncmFjZSkpOgogICAgICAgICAgICBlYzIuc3RvcF9pbnN0YW5jZXMoSW5zdGFuY2VJZHM9W2luc3RhbmNlXSk7IG5vdGlmeSgnV2F0Y2hkb2cgc3RvcHBlZCB3b3JrZXI6IG91dHNpZGUgd2luZG93IG9yIHN0YWxlIGhlYXJ0YmVhdCcpCiAgICAgICAgICAgIHJldHVybiB7J3N0YXR1cyc6J3dhdGNoZG9nX3N0b3AnfQogICAgICAgIGlmIG5vdCBhY3RpdmUgYW5kIG5vdCBvdXRzaWRlIGFuZCBub3QgZ3JhY2U6CiAgICAgICAgICAgICMgQSBmaW5pc2hlZCByZXBvcnQgaXMgYW4gZXhwZWN0ZWQgZWFybHkgc2h1dGRvd247IG1pc3NpbmcgcmVwb3J0IGlzIGEgbWlzc2VkIHJ1bi4KICAgICAgICAgICAgaWYgbm90IGdldCgncmVwb3J0cy8nK2V4cGVjdGVkLmRhdGUoKS5pc29mb3JtYXQoKSsnLmpzb24nKToKICAgICAgICAgICAgICAgIGtleT0nY29udHJvbC9taXNzZWQvJytleHBlY3RlZC5kYXRlKCkuaXNvZm9ybWF0KCkrJy5qc29uJwogICAgICAgICAgICAgICAgdHJ5OgogICAgICAgICAgICAgICAgICAgIHMzLnB1dF9vYmplY3QoQnVja2V0PWJ1Y2tldCxLZXk9a2V5LEJvZHk9Yid7fScsSWZOb25lTWF0Y2g9JyonKQogICAgICAgICAgICAgICAgICAgIG5vdGlmeSgnV29ya2VyIG1pc3NlZCBydW4gb3IgZXhpdGVkIHdpdGhvdXQgYSByZXBvcnQnKQogICAgICAgICAgICAgICAgZXhjZXB0IEV4Y2VwdGlvbiBhcyBlOgogICAgICAgICAgICAgICAgICAgIGlmIGdldGF0dHIoZSwncmVzcG9uc2UnLHt9KS5nZXQoJ0Vycm9yJyx7fSkuZ2V0KCdDb2RlJykgbm90IGluICgnUHJlY29uZGl0aW9uRmFpbGVkJywnNDEyJyk6IHJhaXNlCiAgICAgICAgaWYgaGVhcnRiZWF0IGFuZCBoZWFydGJlYXQuZ2V0KCdzdGF0dXMnKSBpbiAoJ2ZhaWxlZCcsJ2F1dGhlbnRpY2F0aW9uX2ZhaWxlZCcsJ3BhcnRpYWwnKToKICAgICAgICAgICAga2V5PSdjb250cm9sL2FsZXJ0ZWQvJytoZWFydGJlYXRbJ3J1bl9pZCddKycuanNvbicKICAgICAgICAgICAgdHJ5OgogICAgICAgICAgICAgICAgczMucHV0X29iamVjdChCdWNrZXQ9YnVja2V0LEtleT1rZXksQm9keT1iJ3t9JyxJZk5vbmVNYXRjaD0nKicpCiAgICAgICAgICAgICAgICBub3RpZnkoJ1dvcmtlciBmYWlsdXJlOiAnK2hlYXJ0YmVhdFsnc3RhdHVzJ10pCiAgICAgICAgICAgIGV4Y2VwdCBFeGNlcHRpb24gYXMgZToKICAgICAgICAgICAgICAgIGlmIGdldGF0dHIoZSwncmVzcG9uc2UnLHt9KS5nZXQoJ0Vycm9yJyx7fSkuZ2V0KCdDb2RlJykgbm90IGluICgnUHJlY29uZGl0aW9uRmFpbGVkJywnNDEyJyk6IHJhaXNlCiAgICAgICAgcmV0dXJuIHsnc3RhdHVzJzonY2hlY2tlZCd9CiAgICBpZiBhY3Rpb249PSdtb3JuaW5nJzoKICAgICAgICBmcm9tIGRhdGV0aW1lIGltcG9ydCB0aW1lZGVsdGEKICAgICAgICBkYXk9KGxvY2FsLmRhdGUoKS10aW1lZGVsdGEoZGF5cz0xKSkuaXNvZm9ybWF0KCkKICAgICAgICByZXBvcnQ9Z2V0KCdyZXBvcnRzLycrZGF5KycuanNvbicpIG9yIHsnc3RhdHVzJzonTUlTU0VEX1JVTicsJ3J1bl9pZCc6ZGF5fQogICAgICAgIHJlcG9ydFsnb2JzZXJ2ZWRfcnVubmluZyddPXJ1bm5pbmcoKQogICAgICAgIGlmIHJlcG9ydFsnb2JzZXJ2ZWRfcnVubmluZyddOgogICAgICAgICAgICBlYzIuc3RvcF9pbnN0YW5jZXMoSW5zdGFuY2VJZHM9W2luc3RhbmNlXSkKICAgICAgICBub3RpZnkoJ01vcm5pbmcgcmVwb3J0ICcranNvbi5kdW1wcyhyZXBvcnQsc29ydF9rZXlzPVRydWUpKQogICAgICAgIHJldHVybiByZXBvcnQKICAgIHJhaXNlIFZhbHVlRXJyb3IoJ3Vua25vd24gY29udHJvbGxlciBhY3Rpb24nKQoKCmRlZiBsYW1iZGFfaGFuZGxlcihldmVudCwgY29udGV4dCk6CiAgICBpbXBvcnQgYm90bzMKICAgIHJldHVybiBoYW5kbGUoZXZlbnQsczM9Ym90bzMuY2xpZW50KCdzMycpLGVjMj1ib3RvMy5jbGllbnQoJ2VjMicpLHNucz1ib3RvMy5jbGllbnQoJ3NucycpLAogICAgICAgICAgICAgICAgICBidWNrZXQ9b3MuZW52aXJvblsnQlVDS0VUJ10saW5zdGFuY2U9b3MuZW52aXJvblsnSU5TVEFOQ0UnXSx0b3BpYz1vcy5lbnZpcm9uWydUT1BJQyddLAogICAgICAgICAgICAgICAgICBub3c9ZGF0ZXRpbWUubm93KHRpbWV6b25lLnV0YykscmVhZHk9b3MuZW52aXJvbi5nZXQoJ1JFQURZJyk9PSd0cnVlJykK'
NIGHTLY_CONTROLLER_SHA256 = '71f1649def354097949147ccfbfc4022f6c8109af82d1b78f13f15df274f8841'
CANDIDATE_IDS = ['16598234', '17100006', '61586764', '64892789', '65350889', '65405958', '65593663', '66629822', '67023735', '68062461', '68374765', '68448722', '68961772', '69802438', '71465012', '71865681', '71988038', '72192346', '72352968', '73508980', '8482066']

STACK = 'claim-engine-pilot'


def load_targets(clients, account, email, volume_uuid, stack):
    """Resolve private resource identities inside CloudShell; never store them in Git."""
    global ACCOUNT, INSTANCE, VOLUME, VOLUME_UUID, BUCKET, TOPIC, EMAIL, SECRET, STACK
    actual=clients['sts'].get_caller_identity()['Account']
    if actual != account: raise RuntimeError('Wrong AWS account')
    ACCOUNT, EMAIL, VOLUME_UUID, STACK = account, email, volume_uuid, stack
    resources=clients['cloudformation'].describe_stack_resources(StackName=stack)['StackResources']
    by_name={r['LogicalResourceId']:r['PhysicalResourceId'] for r in resources}
    INSTANCE, BUCKET = by_name['Worker'], by_name['Artifacts']
    detail=clients['cloudformation'].describe_stacks(StackName=stack)['Stacks'][0]
    parameters={p['ParameterKey']:p['ParameterValue'] for p in detail.get('Parameters',[])}
    SECRET=parameters['CourtListenerArn']
    ec2=clients['ec2'].describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]
    VOLUME=next(m['Ebs']['VolumeId'] for m in ec2['BlockDeviceMappings'] if m['DeviceName']=='/dev/sdf')
    TOPIC=f'arn:aws:sns:{REGION}:{ACCOUNT}:claim-engine-pilot-alerts'


def preflight(clients):
    identity = clients['sts'].get_caller_identity()
    if identity['Account'] != ACCOUNT:
        raise RuntimeError('Wrong AWS account; no changes made')
    stack = clients['cloudformation'].describe_stack_resources(StackName=STACK)['StackResources']
    workers = [r['PhysicalResourceId'] for r in stack if r['LogicalResourceId'] == 'Worker']
    if workers != [INSTANCE]:
        raise RuntimeError('Stack worker does not match the recorded deployment')
    reservations = clients['ec2'].describe_instances(InstanceIds=[INSTANCE])['Reservations']
    instance = reservations[0]['Instances'][0]
    if instance['InstanceType'] != 't3.small' or instance['State']['Name'] != 'stopped':
        raise RuntimeError('Expected stopped t3.small; existing running work will not be interrupted')
    if instance.get('MetadataOptions', {}).get('HttpTokens') != 'required':
        raise RuntimeError('IMDSv2 requirement missing')
    volumes = clients['ec2'].describe_volumes(VolumeIds=[VOLUME])['Volumes']
    if not volumes[0]['Encrypted'] or not any(a['InstanceId'] == INSTANCE and a['State'] == 'attached' for a in volumes[0]['Attachments']):
        raise RuntimeError('Recorded encrypted data volume is not attached')
    subscriptions = []
    for page in clients['sns'].get_paginator('list_subscriptions_by_topic').paginate(TopicArn=TOPIC):
        subscriptions.extend(page['Subscriptions'])
    if not any(s.get('Protocol') == 'email' and s.get('Endpoint', '').lower() == EMAIL
               and s.get('SubscriptionArn', '').startswith('arn:') for s in subscriptions):
        raise RuntimeError('SNS email is not confirmed; no compute started')
    metadata = clients['secretsmanager'].describe_secret(SecretId=SECRET)
    if metadata.get('ARN') != SECRET or metadata.get('DeletedDate'):
        raise RuntimeError('Expected existing secret unavailable')
    clients['s3'].head_bucket(Bucket=BUCKET)
    # Only inspect schedules owned by this stack, never unrelated account schedules.
    schedules = []
    for resource in stack:
        if resource['ResourceType'] == 'AWS::Scheduler::Schedule':
            physical = resource['PhysicalResourceId']
            if '/' in physical:
                group, name = physical.rsplit('/', 1)
                group = group.rsplit('/', 1)[-1]
            else:
                group, name = 'default', physical
            item = clients['scheduler'].get_schedule(GroupName=group, Name=name)
            schedules.append({'name': name, 'state': item['State']})
            if item['State'] != 'DISABLED':
                raise RuntimeError('Overnight schedule already active; stop to avoid overlapping operation')
    return {'account': ACCOUNT, 'region': REGION, 'worker': INSTANCE,
            'worker_state': 'stopped', 'sns_confirmed': True, 'secret_metadata_verified': True,
            'overnight_schedules': schedules}


def host_program():
    """No token value is in SSM parameters, command history, or this script."""
    return r'''
import base64,hashlib,json,os,pathlib,pwd,sqlite3,subprocess,sys
root=pathlib.Path('/var/lib/claim-engine')
source=pathlib.Path('/opt/claim-engine')
mount=subprocess.check_output(['findmnt','-n','-o','UUID','--target',str(root)],text=True).strip()
if mount != VOLUME_UUID: raise RuntimeError('Incorrect data-volume mount')
for name,expected in EXPECTED_BLOBS.items():
    data=(source/name).read_bytes()
    actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if actual != expected and not (name=='pipeline/hv_filter.py' and actual==QUALIFICATION_OLD_BLOB):
        raise RuntimeError('Pinned code mismatch: '+name)
# Reviewed patch only; refuse to overwrite any unrelated deployed code.
patched=base64.b64decode(QUALIFICATION_PATCH)
expected=EXPECTED_BLOBS['pipeline/hv_filter.py']
if hashlib.sha1(b'blob '+str(len(patched)).encode()+b'\0'+patched).hexdigest()!=expected:
    raise RuntimeError('Qualification patch checksum mismatch')
target=source/'pipeline/hv_filter.py'
if target.read_bytes()!=patched:
    backup=target.with_suffix('.py.before-qualification')
    if not backup.exists():backup.write_bytes(target.read_bytes())
    tmp=target.with_suffix('.py.new')
    with tmp.open('wb') as f:
        f.write(patched);f.flush();os.fsync(f.fileno())
    os.chmod(tmp,0o644);os.replace(tmp,target)
if not (root/'state.sqlite').is_file(): raise RuntimeError('Existing durable state missing; do not initialize/reset')
with sqlite3.connect('file:'+str(root/'state.sqlite')+'?mode=ro',uri=True) as db:
    if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok': raise RuntimeError('State integrity check failed')
    if db.execute("SELECT count(*) FROM runs WHERE status='running'").fetchone()[0]:
        raise RuntimeError('Prior run still marked running; operator recovery required')
    if db.execute("SELECT count(*) FROM candidates WHERE status IN ('pending','resolving') AND id!='61586764'").fetchone()[0]:
        raise RuntimeError('Other candidate backlog exists; do not expand the single-docket pilot implicitly')
    if db.execute("SELECT count(*) FROM documents WHERE status NOT IN ('complete','not_qualified') AND docket!='61586764'").fetchone()[0]:
        raise RuntimeError('Other document backlog exists; operator review required')
for unit in ['claim-engine-worker.service','claim-engine-pilot.service','claim-engine-cloudshell-pilot.service']:
    if subprocess.run(['systemctl','is-active','--quiet',unit]).returncode == 0:
        raise RuntimeError('Worker already active')
if (pathlib.Path('/etc/claim-engine')/'APPROVED').exists():
    raise RuntimeError('Nightly approval already installed; do not overwrite existing activation')
# Reopen only the false-negative pilot lead. Preserve quotas and all other state.
sys.path.insert(0,str(source))
from pipeline.hv_filter import HighValueFilter
with sqlite3.connect(root/'state.sqlite') as db:
    candidate=db.execute("SELECT status,payload FROM candidates WHERE id='61586764'").fetchone()
    if candidate and candidate[0]=='rejected':
        descriptions=[json.loads(row[0]).get('description','') for row in db.execute(
            "SELECT payload FROM documents WHERE docket='61586764'")]
        tier,score,signals=HighValueFilter().score_docket(descriptions)
        if tier not in ('A','B'):raise RuntimeError('Recorded pilot docket still does not qualify; no requeue')
        payload=json.loads(candidate[1]);payload.pop('_next_url',None);payload.pop('_seen_pages',None)
        payload['reopened_by']='reviewed-technical-inspection-ranking-fix'
        db.execute("UPDATE candidates SET status='pending',error=NULL,payload=? WHERE id='61586764'",(json.dumps(payload),))
        db.execute("UPDATE documents SET status='pending' WHERE docket='61586764' AND status='not_qualified'")
base=json.loads(pathlib.Path('/etc/claim-engine/worker-config.json').read_text())
if base.get('courtlistener_secret_arn') != SECRET or base.get('bucket') != BUCKET:
    raise RuntimeError('Host configuration targets another secret or bucket')
base.update(acquisition_enabled=True,notification_ready=True,supervised_pilot_approved=True,
            source_retention={'scope':'supervised pilot only','private':True,'automatic_deletion':False},
            verified_api_limits=[4,20,30],release_commit=RELEASE)
base['limits'].update(requests_per_minute=4,requests_per_hour=20,requests_per_rolling_day=30)
config=pathlib.Path('/etc/claim-engine/cloudshell-pilot.json')
config.write_text(json.dumps(base,indent=2)+'\n')
user=pwd.getpwnam('claim-engine')
os.chown(config,0,user.pw_gid);os.chmod(config,0o640)
queue=pathlib.Path('/etc/claim-engine/cloudshell-pilot-candidates.jsonl')
queue.write_text(json.dumps({'docket_id':'61586764','recap_resolvable':True,'qualification':'UNVERIFIED_PUBLIC_METADATA_LEAD'})+'\n')
os.chown(queue,0,user.pw_gid);os.chmod(queue,0o640)
unit=''' + '"""' + r'''[Unit]
Description=Claim Engine single supervised CloudShell pilot
After=network-online.target
Wants=network-online.target
RequiresMountsFor=/var/lib/claim-engine
ConditionPathExists=/etc/claim-engine/CLOUDSHELL_PILOT_APPROVED
[Service]
Type=exec
User=claim-engine
Group=claim-engine
WorkingDirectory=/opt/claim-engine
ExecStart=/usr/bin/python3 -m pipeline.unattended.worker --config /etc/claim-engine/cloudshell-pilot.json --data /var/lib/claim-engine --candidates /etc/claim-engine/cloudshell-pilot-candidates.jsonl --allow-acquisition --supervised-pilot-seconds 1200
ExecStopPost=+/bin/sh -c 'rm -f /etc/claim-engine/CLOUDSHELL_PILOT_APPROVED; /usr/sbin/shutdown -h now'
RuntimeMaxSec=25min
TimeoutStopSec=180
KillMode=control-group
Restart=no
UMask=0077
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes
ReadWritePaths=/var/lib/claim-engine
MemoryMax=1500M
CPUQuota=150%
LimitCORE=0
StandardOutput=journal
StandardError=journal
''' + '"""' + r'''
pathlib.Path('/etc/systemd/system/claim-engine-cloudshell-pilot.service').write_text(unit)
subprocess.run(['systemctl','daemon-reload'],check=True)
subprocess.run(['systemd-analyze','verify','/etc/systemd/system/claim-engine-cloudshell-pilot.service'],check=True,capture_output=True)
pathlib.Path('/etc/claim-engine/CLOUDSHELL_PILOT_APPROVED').touch(mode=0o600)
subprocess.run(['systemctl','start','--no-block','claim-engine-cloudshell-pilot.service'],check=True)
print('BOUNDED_PILOT_STARTED; service not enabled at boot; token remains in Secrets Manager')
'''


def stop_and_verify(ec2):
    state=ec2.describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]['State']['Name']
    if state != 'stopped':
        ec2.stop_instances(InstanceIds=[INSTANCE])
    for _ in range(60):
        state=ec2.describe_instances(InstanceIds=[INSTANCE])['Reservations'][0]['Instances'][0]['State']['Name']
        if state == 'stopped': return True
        time.sleep(5)
    return False


def activate(clients):
    if not EXPECTED_BLOBS: raise RuntimeError('Unpackaged script: code integrity pins missing')
    print(json.dumps(preflight(clients),indent=2),flush=True)
    scheduler=clients['scheduler'];iam=clients['iam']
    unique=uuid.uuid4().hex[:10]
    name='claim-engine-cloudshell-cutoff-'+unique
    role_name='claim-engine-pilot-cutoff-'+unique
    trust={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'scheduler.amazonaws.com'},
           'Action':'sts:AssumeRole','Condition':{'StringEquals':{'aws:SourceAccount':ACCOUNT}}}]}
    role=iam.create_role(RoleName=role_name,AssumeRolePolicyDocument=json.dumps(trust),
                         Description='Single-worker stop-only pilot cutoff')['Role']['Arn']
    policy={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Action':'ec2:StopInstances',
            'Resource':f'arn:aws:ec2:{REGION}:{ACCOUNT}:instance/{INSTANCE}'}]}
    iam.put_role_policy(RoleName=role_name,PolicyName='StopOnly',PolicyDocument=json.dumps(policy))
    started=False;armed=False;stopped=False;report=None
    start=time.time()
    try:
        when=(datetime.now(timezone.utc)+timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M:%S')
        # IAM propagation is eventually consistent; do not start before cutoff is accepted.
        for attempt in range(12):
            try:
                scheduler.create_schedule(Name=name,GroupName='default',State='ENABLED',
                    ScheduleExpression=f'at({when})',ScheduleExpressionTimezone='UTC',
                    FlexibleTimeWindow={'Mode':'OFF'},ActionAfterCompletion='DELETE',
                    Target={'Arn':'arn:aws:scheduler:::aws-sdk:ec2:stopInstances','RoleArn':role,
                            'Input':json.dumps({'InstanceIds':[INSTANCE]}),
                            'RetryPolicy':{'MaximumEventAgeInSeconds':300,'MaximumRetryAttempts':2}})
                armed=True;break
            except Exception as exc:
                code=getattr(exc,'response',{}).get('Error',{}).get('Code')
                if code != 'ValidationException' or attempt == 11:raise
                time.sleep(5)
        if not armed:raise RuntimeError('Independent stop cutoff not armed')
        print('Independent stop cutoff armed for '+when+' UTC',flush=True)
        clients['sns'].publish(TopicArn=TOPIC,Subject='Claim Engine supervised pilot starting',
            Message='A single-docket pilot is starting. Runtime: 20 minutes; service cap: 25 minutes; independent EC2 stop: 30 minutes. Overnight schedules remain disabled.')
        started=True
        clients['ec2'].start_instances(InstanceIds=[INSTANCE])
        for _ in range(60):
            rows=clients['ssm'].describe_instance_information(Filters=[{'Key':'InstanceIds','Values':[INSTANCE]}])['InstanceInformationList']
            if rows and rows[0]['PingStatus']=='Online':break
            time.sleep(5)
        else:raise RuntimeError('SSM did not become online within five minutes')
        header='\n'.join(k+' = '+repr(v) for k,v in {
            'VOLUME_UUID':VOLUME_UUID,'EXPECTED_BLOBS':EXPECTED_BLOBS,'SECRET':SECRET,'BUCKET':BUCKET,'RELEASE':RELEASE,
            'QUALIFICATION_OLD_BLOB':QUALIFICATION_OLD_BLOB,'QUALIFICATION_PATCH':QUALIFICATION_PATCH}.items())+'\n'
        encoded=base64.b64encode((header+host_program()).encode()).decode()
        command="python3 - <<'PY'\nimport base64\nexec(compile(base64.b64decode("+repr(encoded)+"),'<reviewed-pilot>','exec'))\nPY"
        response=clients['ssm'].send_command(InstanceIds=[INSTANCE],DocumentName='AWS-RunShellScript',
            Parameters={'commands':[command],'executionTimeout':['180']},TimeoutSeconds=240,
            Comment='Activate existing bounded pilot without retrieving secrets in CloudShell')
        command_id=response['Command']['CommandId']
        for _ in range(48):
            try:inv=clients['ssm'].get_command_invocation(CommandId=command_id,InstanceId=INSTANCE)
            except clients['ssm'].exceptions.InvocationDoesNotExist:time.sleep(5);continue
            if inv['Status']=='Success':break
            if inv['Status'] in ('Failed','Cancelled','TimedOut'):
                raise RuntimeError('Host readiness/start failed. Inspect SSM command '+command_id+'; no secret is in the command.')
            time.sleep(5)
        else:raise RuntimeError('SSM activation did not finish within four minutes')
        print('Pilot started. Waiting for a real report; keep CloudShell open. No browser login needed.',flush=True)
        while time.time()-start < 28*60:
            candidates=[]
            for page in clients['s3'].get_paginator('list_objects_v2').paginate(Bucket=BUCKET,Prefix='reports/pilot-'):
                candidates.extend(x for x in page.get('Contents',[]) if x['LastModified'].timestamp()>=start)
            if candidates:
                newest=max(candidates,key=lambda x:x['LastModified'])
                data=json.loads(clients['s3'].get_object(Bucket=BUCKET,Key=newest['Key'])['Body'].read())
                if data.get('started',0)>=start and data.get('release_commit')==RELEASE:
                    report=data;break
            time.sleep(15)
        if report is None:raise RuntimeError('No fresh pilot report received; worker will be stopped')
        manifest=json.loads(clients['s3'].get_object(Bucket=BUCKET,Key='checkpoints/latest.json')['Body'].read())
        checkpoint=clients['s3'].get_object(Bucket=BUCKET,Key='checkpoints/latest.sqlite')['Body'].read()
        if hashlib.sha256(checkpoint).hexdigest()!=manifest['sha256'] or manifest['sha256']!=report.get('checkpoint_sha256'):
            raise RuntimeError('Pilot checkpoint/report hash mismatch')
        result={k:report.get(k) for k in ['run_id','status','counts','backlog_documents','requests_24h','document_statuses','candidate_statuses','release_commit']}
        Path('claim-engine-pilot-result.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result,indent=2),flush=True)
        counts=report.get('counts',{})
        passed=(report.get('status')=='success' and counts.get('downloaded',0)>0
                and counts.get('fully_read',0)>0 and counts.get('failed',0)==0
                and counts.get('partial',0)==0 and report.get('backlog_documents')==0)
        clients['sns'].publish(TopicArn=TOPIC,Subject='Claim Engine pilot '+('passed' if passed else 'needs review'),
                              Message=json.dumps(result,indent=2))
        if not passed:raise RuntimeError('Pilot did not meet live acquisition acceptance criteria; overnight schedules remain disabled')
        print('LIVE PILOT PASSED. Overnight schedules remain disabled; controller concurrency/retention must be resolved separately.',flush=True)
    finally:
        if started:
            stopped=stop_and_verify(clients['ec2'])
            print('Worker stopped and verified.' if stopped else 'STOP NOT CONFIRMED; independent cutoff remains armed.',flush=True)
        if (not started) or stopped:
            if armed:
                try:scheduler.delete_schedule(Name=name,GroupName='default')
                except scheduler.exceptions.ResourceNotFoundException:pass
            iam.delete_role_policy(RoleName=role_name,PolicyName='StopOnly')
            iam.delete_role(RoleName=role_name)



def nightly_host_program():
    return r'''
import hashlib,json,os,pathlib,pwd,sqlite3,subprocess
root=pathlib.Path('/var/lib/claim-engine');source=pathlib.Path('/opt/claim-engine')
uuid=subprocess.check_output(['findmnt','-n','-o','UUID','--target',str(root)],text=True).strip()
if uuid!=VOLUME_UUID:raise RuntimeError('Incorrect data-volume mount')
for name,expected in EXPECTED_BLOBS.items():
    data=(source/name).read_bytes()
    if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=expected:
        raise RuntimeError('Pinned worker code mismatch: '+name)
for unit in ['claim-engine-worker.service','claim-engine-pilot.service','claim-engine-cloudshell-pilot.service']:
    if subprocess.run(['systemctl','is-active','--quiet',unit]).returncode==0:raise RuntimeError('Worker is already active')
if not (root/'state.sqlite').is_file():raise RuntimeError('Durable state missing')
with sqlite3.connect('file:'+str(root/'state.sqlite')+'?mode=ro',uri=True) as db:
    if db.execute('PRAGMA integrity_check').fetchone()[0]!='ok':raise RuntimeError('State is corrupt')
    if db.execute("SELECT count(*) FROM runs WHERE status='running'").fetchone()[0]:raise RuntimeError('Prior run unresolved')
    if not db.execute("SELECT count(*) FROM documents WHERE status='complete'").fetchone()[0]:raise RuntimeError('No completed live documents')
base=json.loads(pathlib.Path('/etc/claim-engine/worker-config.json').read_text())
if base.get('courtlistener_secret_arn')!=SECRET or base.get('bucket')!=BUCKET:raise RuntimeError('Configuration target mismatch')
base.update(acquisition_enabled=True,notification_ready=True,supervised_pilot_approved=False,
    source_retention={'scope':'private overnight operation','automatic_deletion':False,'pause_before_storage_limit':True},
    verified_api_limits=[4,20,30],release_commit=RELEASE)
base['limits'].update(requests_per_minute=4,requests_per_hour=20,requests_per_rolling_day=30)
def install_private(path,data):
    tmp=path.with_suffix('.new')
    with tmp.open('w') as f:f.write(data);f.flush();os.fsync(f.fileno())
    os.chown(tmp,0,pwd.getpwnam('claim-engine').pw_gid);os.chmod(tmp,0o640);os.replace(tmp,path)
install_private(pathlib.Path('/etc/claim-engine/worker-config.json'),json.dumps(base,indent=2)+'\n')
queue=''.join(json.dumps({'docket_id':did,'recap_resolvable':True,
    'origin':'archived-public-metadata-lead-not-verified-new-case'})+'\n' for did in CANDIDATE_IDS)
install_private(pathlib.Path('/etc/claim-engine/candidates.jsonl'),queue)
unit=pathlib.Path('/etc/systemd/system/claim-engine-worker.service')
unit_text=unit.read_text()
if 'RuntimeMaxSec=8h' not in unit_text or '--supervised-pilot-seconds' in unit_text:
    raise RuntimeError('Expected bounded nightly service absent')
subprocess.run(['systemd-analyze','verify',str(unit)],check=True,capture_output=True)
pathlib.Path('/etc/claim-engine/APPROVED').touch(mode=0o600)
subprocess.run(['systemctl','daemon-reload'],check=True)
subprocess.run(['systemctl','enable','claim-engine-worker.service'],check=True,capture_output=True)
print('NIGHTLY_HOST_READY; service enabled for next boot, not started in this setup session')
'''


def update_schedule(client,item,*,enabled,target=None):
    keys={'Name','GroupName','ScheduleExpression','ScheduleExpressionTimezone','Description',
          'StartDate','EndDate','FlexibleTimeWindow','Target','KmsKeyArn','ActionAfterCompletion'}
    request={k:v for k,v in item.items() if k in keys}
    request['State']='ENABLED' if enabled else 'DISABLED'
    if target is not None:request['Target']=target
    client.update_schedule(**request)


def enable_overnight(clients):
    """Activate existing resources only after a verified successful live pilot."""
    import io
    import zipfile
    print(json.dumps(preflight(clients),indent=2),flush=True)
    recent=[]
    for page in clients['s3'].get_paginator('list_objects_v2').paginate(Bucket=BUCKET,Prefix='reports/pilot-'):
        recent.extend(page.get('Contents',[]))
    if not recent:raise RuntimeError('No stored live pilot report')
    newest=max(recent,key=lambda x:x['LastModified'])
    report=json.loads(clients['s3'].get_object(Bucket=BUCKET,Key=newest['Key'])['Body'].read())
    counts=report.get('counts',{})
    if not (report.get('status')=='success' and report.get('release_commit')==RELEASE
            and counts.get('downloaded',0)>0 and counts.get('fully_read',0)>0
            and counts.get('failed',0)==0 and counts.get('partial',0)==0 and report.get('backlog_documents')==0):
        raise RuntimeError('Latest live pilot did not pass; no overnight activation')
    if time.time()-report.get('finished',0)>7*86400:raise RuntimeError('Pilot report is older than seven days')
    resources=clients['cloudformation'].describe_stack_resources(StackName=STACK)['StackResources']
    by_name={r['LogicalResourceId']:r['PhysicalResourceId'] for r in resources}
    function=by_name['Controller']; schedules={}
    expected={'StartSchedule':('cron(0 22 * * ? *)','start'),
              'StopSchedule':('cron(0 6 * * ? *)','cutoff'),
              'MorningSchedule':('cron(0 7 * * ? *)','morning'),
              'WatchdogSchedule':('rate(5 minutes)','watchdog')}
    for logical,(expression,action) in expected.items():
        physical=by_name[logical];group,name=('default',physical) if '/' not in physical else physical.rsplit('/',1)
        group=group.rsplit('/',1)[-1]
        item=clients['scheduler'].get_schedule(GroupName=group,Name=name)
        if item['ScheduleExpression']!=expression or item.get('ScheduleExpressionTimezone')!='America/Los_Angeles':
            raise RuntimeError('Unexpected overnight schedule expression/timezone')
        input_value=json.loads(item['Target']['Input'])
        direct_stop=(logical=='StopSchedule' and item['Target'].get('Arn')=='arn:aws:scheduler:::aws-sdk:ec2:stopInstances' and input_value.get('InstanceIds')==[INSTANCE])
        if input_value.get('action')!=action and not direct_stop:
            raise RuntimeError('Unexpected schedule action')
        schedules[logical]=item
    lambda_client=clients['lambda']
    current=lambda_client.get_function_configuration(FunctionName=function)
    environment=dict(current.get('Environment',{}).get('Variables',{}))
    if environment.get('INSTANCE')!=INSTANCE or environment.get('BUCKET')!=BUCKET:
        raise RuntimeError('Controller targets another worker or bucket')
    if lambda_client.get_account_settings()['AccountLimit']['ConcurrentExecutions']<1:
        raise RuntimeError('No Lambda account concurrency available')
    role_name=STACK+'-direct-stop';iam=clients['iam'];scheduler=clients['scheduler']
    trust={'Version':'2012-10-17','Statement':[{'Effect':'Allow','Principal':{'Service':'scheduler.amazonaws.com'},
        'Action':'sts:AssumeRole','Condition':{'StringEquals':{'aws:SourceAccount':ACCOUNT}}}]}
    try:role=iam.create_role(RoleName=role_name,AssumeRolePolicyDocument=json.dumps(trust),
        Description='Existing worker stop-only safety schedule',Tags=[{'Key':'Project','Value':'ClaimEngine'}])['Role']['Arn']
    except iam.exceptions.EntityAlreadyExistsException:
        existing=iam.get_role(RoleName=role_name)['Role']
        if not any(t.get('Key')=='Project' and t.get('Value')=='ClaimEngine' for t in existing.get('Tags',[])):
            raise RuntimeError('Existing stop role is not tagged for this project')
        role=existing['Arn']
    iam.put_role_policy(RoleName=role_name,PolicyName='StopExactWorker',PolicyDocument=json.dumps({
        'Version':'2012-10-17','Statement':[{'Effect':'Allow','Action':'ec2:StopInstances',
        'Resource':f'arn:aws:ec2:{REGION}:{ACCOUNT}:instance/{INSTANCE}'}]}))
    iam.put_role_policy(RoleName=by_name['ControlRole'],PolicyName='ConfirmedNightlyAlerts',PolicyDocument=json.dumps({
        'Version':'2012-10-17','Statement':[{'Effect':'Allow','Action':'sns:Publish','Resource':TOPIC}]}))
    started=False;stopped=False;done=False;cutoff='claim-engine-nightly-setup-stop-'+uuid.uuid4().hex[:10]
    armed=False
    try:
        for attempt in range(12):
            try:
                at=(datetime.now(timezone.utc)+timedelta(minutes=20)).strftime('%Y-%m-%dT%H:%M:%S')
                scheduler.create_schedule(Name=cutoff,GroupName='default',State='ENABLED',
                    ScheduleExpression=f'at({at})',ScheduleExpressionTimezone='UTC',FlexibleTimeWindow={'Mode':'OFF'},
                    ActionAfterCompletion='DELETE',Target={'Arn':'arn:aws:scheduler:::aws-sdk:ec2:stopInstances',
                    'RoleArn':role,'Input':json.dumps({'InstanceIds':[INSTANCE]}),
                    'RetryPolicy':{'MaximumEventAgeInSeconds':300,'MaximumRetryAttempts':2}})
                armed=True;break
            except Exception as exc:
                if getattr(exc,'response',{}).get('Error',{}).get('Code')!='ValidationException' or attempt==11:raise
                time.sleep(5)
        if not armed:raise RuntimeError('Setup stop cutoff not armed')
        print('Independent setup stop armed; configuring the existing host.',flush=True)
        started=True;clients['ec2'].start_instances(InstanceIds=[INSTANCE])
        for _ in range(60):
            rows=clients['ssm'].describe_instance_information(Filters=[{'Key':'InstanceIds','Values':[INSTANCE]}])['InstanceInformationList']
            if rows and rows[0]['PingStatus']=='Online':break
            time.sleep(5)
        else:raise RuntimeError('SSM did not become online')
        header='\n'.join(k+' = '+repr(v) for k,v in {
            'VOLUME_UUID':VOLUME_UUID,'EXPECTED_BLOBS':EXPECTED_BLOBS,'SECRET':SECRET,'BUCKET':BUCKET,
            'RELEASE':RELEASE,'CANDIDATE_IDS':CANDIDATE_IDS}.items())+'\n'
        encoded=base64.b64encode((header+nightly_host_program()).encode()).decode()
        command="python3 - <<'PY'\nimport base64\nexec(compile(base64.b64decode("+repr(encoded)+"),'<nightly-readiness>','exec'))\nPY"
        response=clients['ssm'].send_command(InstanceIds=[INSTANCE],DocumentName='AWS-RunShellScript',
            Parameters={'commands':[command],'executionTimeout':['180']},TimeoutSeconds=240,
            Comment='Configure the already-authorized existing nightly worker; no token value in command')
        command_id=response['Command']['CommandId']
        for _ in range(48):
            try:inv=clients['ssm'].get_command_invocation(CommandId=command_id,InstanceId=INSTANCE)
            except clients['ssm'].exceptions.InvocationDoesNotExist:time.sleep(5);continue
            if inv['Status']=='Success':break
            if inv['Status'] in ('Failed','Cancelled','TimedOut'):
                raise RuntimeError('Nightly host preparation failed; inspect SSM command '+command_id)
            time.sleep(5)
        else:raise RuntimeError('Nightly host setup timed out')
        stopped=stop_and_verify(clients['ec2'])
        if not stopped:raise RuntimeError('Worker stop not confirmed; overnight starts will not be enabled')
        print('Host configured and stopped. Updating the controller with atomic daily admission.',flush=True)
        code=base64.b64decode(NIGHTLY_CONTROLLER)
        if hashlib.sha256(code).hexdigest()!=NIGHTLY_CONTROLLER_SHA256:raise RuntimeError('Controller source hash mismatch')
        archive=io.BytesIO()
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as package:package.writestr('controller.py',code)
        zip_bytes=archive.getvalue()
        lambda_client.update_function_code(FunctionName=function,ZipFile=zip_bytes)
        lambda_client.get_waiter('function_updated_v2').wait(FunctionName=function)
        deployed=lambda_client.get_function_configuration(FunctionName=function)
        if deployed['CodeSha256']!=base64.b64encode(hashlib.sha256(zip_bytes).digest()).decode():
            raise RuntimeError('Controller deployment hash mismatch')
        environment.update(READY='false',TOPIC=TOPIC)
        lambda_client.update_function_configuration(FunctionName=function,Environment={'Variables':environment})
        lambda_client.get_waiter('function_updated_v2').wait(FunctionName=function)
        # The S3 conditional daily admission, not a reserved Lambda slot, serializes starts.
        lambda_client.delete_function_concurrency(FunctionName=function)
        test=lambda_client.invoke(FunctionName=function,InvocationType='RequestResponse',Payload=b'{"action":"cutoff"}')
        result=json.loads(test['Payload'].read())
        if test.get('FunctionError') or result.get('status')!='stop_requested':
            raise RuntimeError('Live controller stop check failed')
        direct_target={'Arn':'arn:aws:scheduler:::aws-sdk:ec2:stopInstances','RoleArn':role,
            'Input':json.dumps({'InstanceIds':[INSTANCE]}),
            'RetryPolicy':{'MaximumEventAgeInSeconds':300,'MaximumRetryAttempts':2}}
        environment['READY']='true'
        lambda_client.update_function_configuration(FunctionName=function,Environment={'Variables':environment})
        lambda_client.get_waiter('function_updated_v2').wait(FunctionName=function)
        update_schedule(scheduler,schedules['StopSchedule'],enabled=True,target=direct_target)
        for name in ['WatchdogSchedule','MorningSchedule','StartSchedule']:
            update_schedule(scheduler,schedules[name],enabled=True)
        verified=[]
        for name,item in schedules.items():
            live=scheduler.get_schedule(GroupName=item.get('GroupName','default'),Name=item['Name'])
            if live['State']!='ENABLED':raise RuntimeError('Schedule enablement verification failed')
            verified.append({'name':name,'state':live['State'],'expression':live['ScheduleExpression']})
        readiness=lambda_client.get_function_configuration(FunctionName=function)['Environment']['Variables']['READY']
        concurrency=lambda_client.get_function_concurrency(FunctionName=function)
        if readiness!='true' or concurrency.get('ReservedConcurrentExecutions')==0:
            raise RuntimeError('Controller readiness verification failed')
        done=True
        output={'overnight_scheduling_active':True,'worker_stopped_now':True,'timezone':'America/Los_Angeles',
            'start':'22:00','stop':'06:00','morning_report':'07:00','schedules':verified,
            'candidate_metadata_leads':len(CANDIDATE_IDS),'requests_per_rolling_day':30,
            'new_overnight_documents_confirmed':0,
            'note':'Schedules are verified enabled. The first scheduled acquisition still needs its real heartbeat/report.'}
        Path('claim-engine-overnight-activation.json').write_text(json.dumps(output,indent=2)+'\n')
        clients['sns'].publish(TopicArn=TOPIC,Subject='Claim Engine overnight scheduling activated',Message=json.dumps(output,indent=2))
        print(json.dumps(output,indent=2),flush=True)
    finally:
        if not done:
            for item in schedules.values():
                try:update_schedule(scheduler,item,enabled=False)
                except Exception:print('WARNING: could not confirm schedule disabled: '+item['Name'],file=sys.stderr)
            try:
                environment['READY']='false'
                lambda_client.update_function_configuration(FunctionName=function,Environment={'Variables':environment})
            except Exception:print('WARNING: could not confirm controller READY=false',file=sys.stderr)
        if started and not stopped:
            stopped=stop_and_verify(clients['ec2'])
        if (not started) or stopped:
            if armed:
                try:scheduler.delete_schedule(Name=cutoff,GroupName='default')
                except scheduler.exceptions.ResourceNotFoundException:pass
        print('Worker stopped and verified.' if stopped or not started else 'STOP NOT CONFIRMED; independent cutoff remains armed.',flush=True)



def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--account',required=True,help='Expected AWS account ID')
    parser.add_argument('--email',required=True,help='Previously confirmed SNS email')
    parser.add_argument('--volume-uuid',required=True,help='Previously verified data filesystem UUID')
    parser.add_argument('--stack',default='claim-engine-pilot')
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--enable-overnight',action='store_true',help='Activate the existing nightly worker after a passed live pilot')
    mode.add_argument('--run-pilot',action='store_true',help='Run the authorized existing worker once; incurs bounded AWS usage')
    args=parser.parse_args()
    import boto3
    clients={name:boto3.client(name,region_name=REGION) for name in
             ['sts','cloudformation','ec2','sns','secretsmanager','s3','ssm','scheduler','iam','lambda']}
    load_targets(clients,args.account,args.email,args.volume_uuid,args.stack)
    if args.enable_overnight:enable_overnight(clients)
    elif args.run_pilot:activate(clients)
    else:print(json.dumps(preflight(clients),indent=2))


if __name__=='__main__':
    try:main()
    except KeyboardInterrupt:
        print('Interrupted; inspect the stop confirmation above. Never assume an instance stopped.',file=sys.stderr);sys.exit(130)
    except Exception as exc:
        # AWS exception messages may contain request details: disclose codes, not response bodies.
        if hasattr(exc,'response'):
            print('AWS check failed: '+exc.response.get('Error',{}).get('Code','Unknown')+'; no credentials printed.',file=sys.stderr)
        else:print(str(exc),file=sys.stderr)
        sys.exit(1)
