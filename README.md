# Stage a GPT-2 container for Azure

The default run builds a GPT-2 image, tests the FastAPI routes without network access, publishes to GHCR and verifies the digest. It does not contact Azure. A separate opt-in deployment targets a preconfigured internal Container App on port 8000. Configure GitHub environment `staging` with project-scoped Azure OIDC and variables CLIENT_ID, TENANT_ID, SUBSCRIPTION_ID, GROUP and APP. The app must have pull access to the image. Verify resource limits and remove temporary resources after use.

This educational fork uses [GPT-2](https://huggingface.co/openai-community/gpt2) for generated text. Keep it isolated. The course dependencies are historical. See [model license](GPT2-LICENSE) and the upstream [service license](LICENSE).
