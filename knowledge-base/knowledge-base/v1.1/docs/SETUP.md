# Setup & Run (v1.1)

Pure Python 3 + numpy. No paid services, no server. From `knowledge-base/v1.1/`:

```bash
# (re)build issue layer, strategy engine, playbooks, relationships/schemas
python code/issue_extractor.py  <auto-extracted dir> data
python code/issue_strategy_engine.py  data
python code/build_playbooks.py  data
python code/build_rel_schema.py

# retrieve
python code/hybrid_retrieval.py "hail vs wear and tear on a roof" --mechanism roof_wind_hail --require_documented_carrier

# analyze an active claim (5 demos -> demos/)
python code/claim_analysis_demo.py demos

# call the API
python code/copilot_api.py request.json   # or import dispatch()
```

Note: scripts write UTF-8 files; on Windows terminals, read the JSON outputs from files rather than piping to a cp1252 console.
