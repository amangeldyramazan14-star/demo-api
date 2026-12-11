import json
import time
import uuid
from urllib.request import Request, urlopen

BASE_URL = "http://127.0.0.1:8080"

def api(method, path, data=None):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    headers = {"Content-Type": "application/json"} if data is not None else {}
    req = Request(BASE_URL + path, data=body, headers=headers, method=method)
    with urlopen(req, timeout=10) as response:
        content = response.read()
        return json.loads(content) if content else None

project = api("POST", "/api/projects", {
    "name": "load-" + uuid.uuid4().hex[:10]
})

project_id = project["id"]
print(f"Project {project_id}. Load started. Ctrl+C to stop.", flush=True)

i = 0

try:
    while True:
        i += 1
        try:
            task = api("POST", "/api/tasks", {
                "projectId": project_id,
                "title": f"Load task {i}"
            })

            api("PATCH", f"/api/tasks/{task['id']}/status", {
                "status": "InProgress"
            })

            api("GET", f"/api/tasks?projectId={project_id}&status=Todo")

            if i % 20 == 0:
                print(f"iterations: {i}", flush=True)

        except Exception as error:
            print(f"error: {error}", flush=True)

        time.sleep(0.3)

except KeyboardInterrupt:
    print("\nLoad stopped.")
