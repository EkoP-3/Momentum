"""Set kurulurken çekimin eşya bilgisine bakmak için: bake.json içindeki stage_data."""
import json, sys
try: _a = sys.argv[sys.argv.index("--") + 1:]; data = next((json.load(open(x)).get("stage_data") or {} for x in _a if x.endswith("bake.json")), {})
except Exception: data = {}
