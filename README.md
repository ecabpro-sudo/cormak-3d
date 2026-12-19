# Cormak AI 3D Model Generator for Python

Turn a product photo or concept sketch into a textured GLB for a web storefront. This official AI 3D SDK gives Python applications access to Cormak's 3D generation service.

Cormak is a multifunctional AI platform for entrepreneurs testing a business idea on a small budget. Build a site, create product visuals and prepare marketing content in one workspace.

[Homepage](https://cormak.app/) · [Studio](https://app.cormak.app/3d) · [Registration](https://app.cormak.app/?lang=en) · [Documentation](https://cormak.app/api/docs) · [API keys](https://app.cormak.app/api) · [Source](https://github.com/ecabpro-sudo/cormak-3d)

[Plan a base model and color variants with a Python example](https://cormak-group.gitlab.io/3d/) in the Cormak API field guide.

## How do I get an API key?

1. [Register with Cormak](https://app.cormak.app/?lang=en) using Sign up and verify your email. Developer API access requires Pro, Business or Elite.
2. Open the [API dashboard](https://app.cormak.app/api), create a key and copy it once. Set CORMAK_API_KEY in your server's secret manager. Keep it out of notebooks, browser code and Git.
3. Call `client.account()` to check `ai_credits`, key limits and `ai_consent_required`. If needed, accept AI processing in [Settings](https://app.cormak.app/settings).

## Text to 3D quickstart

Requires Python 3.10+ with no runtime dependencies. Run `python -m pip install cormak-3d` and set the environment variable before running this example.

```python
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
```

## How does Image to 3D work?

Replace the options above before quoting. Use PNG, JPEG or WebP up to 2,250,000 bytes per file. Only submit material you have permission to process.

```python
from cormak_3d import image

options = {
    "input_mode": "photo",
    "images": [image("teapot.jpg")],
    "quality": "basic",
}
```

A clean photograph with a plain background helps isolate the object. Review the silhouette from several angles before publishing. A generated mesh is a visual approximation, unsuitable for precise manufacturing measurements.

## Can I edit the model for free?

Yes. Open the [free built-in Cormak 3D editor](https://cormak.app/features/ai-3d-generator) in your browser to refine the generated model and export it without spending more generation credits. This lets a seller revise a product mockup without installing desktop modeling software. AI generation itself costs credits.

## When is Cormak a Meshy Alternative?

Choose this workflow when you want a Python 3D Generation API, browser editing and a business website on the same platform. Cormak currently exposes Meshy 7.1 through its API. The difference is the workflow and shared billing. Basic costs up to 25 credits, Medium 35 and High 50 before account discounts. Start with Basic for layout tests. Medium and High add PBR textures. The server checks the submitted credit ceiling. A quote prices quality only and does not validate your photo.

## How do I recover a job or handle errors?

- `client.models()` lists current options. `client.status(job_id)` returns the job including status and credits. Use the job ID to resume polling after a restart.
- `client.wait(job_id, timeout=900, interval=10)` returns output metadata. Fetch the temporary URL privately without an Authorization header. Request status again for a fresh URL while the asset is retained.
- Catch `cormak_3d.CormakError` and inspect `.code` and `.status`. Check the key on 401, review billing on insufficient_credits and back off on 429. Invalid local input can raise ValueError.
- TimeoutError stops polling only. If submission lost its response, repeat the same payload with the original request UUID to avoid duplicate charges. Never automatically resubmit an unknown result under a fresh ID.

Run tests with `python -m pip install pytest` followed by `python -m pytest`. Tests simulate the API and consume no credits.

## Official Cormak SDKs

Use a server-side SDK to track generation jobs from your application. Choose the client for your runtime and keep the request ID with your queue record.

| Task | PHP | Python |
| --- | --- | --- |
| Video | [PHP guide](https://cormak.app/developers/php-ai-video-generator) · [Source](https://github.com/ecabpro-sudo/cormak-video-php) · [Composer](https://packagist.org/packages/cormak/video) | [Python SDK](https://github.com/ecabpro-sudo/cormak-video) |
| 3D | [PHP guide](https://cormak.app/developers/php-ai-3d-generator) · [Source](https://github.com/ecabpro-sudo/cormak-3d-php) · [Composer](https://packagist.org/packages/cormak/3d) | [Python SDK](https://github.com/ecabpro-sudo/cormak-3d) |
