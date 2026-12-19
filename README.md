# Stage a GPT-2 container for Azure

The default run builds a GPT-2 image, tests the FastAPI routes without network access, publishes to GHCR and verifies the digest. It does not contact Azure.

Run the manual deployment workflow on main with the verified digest, resource group and app name. It requires an anonymously readable GHCR image and an internal Container App on port 8000. Federate the repository main branch with a temporary Azure identity scoped to this app and supply the non-password identifiers as repository secrets AZ_CLIENT_ID, AZ_TENANT_ID and AZ_SUBSCRIPTION_ID. The test uses one 2 CPU / 4 GiB replica. Test the API inside the app, then delete the temporary group, identity and identifiers immediately to stop charges.

This educational fork uses [GPT-2](https://huggingface.co/openai-community/gpt2) for generated text. Keep it isolated. The course dependencies are historical. See [model license](GPT2-LICENSE) and the upstream [service license](LICENSE).
