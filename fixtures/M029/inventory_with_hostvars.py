#!/usr/bin/env python3
import json
print(json.dumps({'apme_fixture_hosts': {'hosts': ['fixture_host']}, '_meta': {'hostvars': {'fixture_host': {}}}}))
