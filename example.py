from uuid import uuid4
from cormak_3d import Client

client = Client()
options = {
    "input_mode": "prompt",
    "prompt": "A matte blue ceramic teapot with a bamboo handle",
    "quality": "basic",
}
price = client.quote(**options)
print(price["credits"], price["currency"])
if input("Spend credits? Type yes to continue: ") == "yes":
    request_id = str(uuid4())
    print("Request", request_id, flush=True)
    job = client.submit(request_id=request_id, max_credits=price["credits"], **options)
    print("Job", job["id"], flush=True)
    output = client.wait(job["id"])
    # Keep this temporary signed link private.
    result_url = output["url"]
    print("Ready", output.get("mime_type"))
