# Streamlit Cloud Deployment

## Secrets Configuration

In Streamlit Cloud, set the following secrets:

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

## Deployment Steps

1. Push this repository to GitHub
2. Go to [Streamlit Cloud](https://share.streamlit.io/)
3. Connect your GitHub repository
4. Set the main file path to `run.py`
5. Add the secrets in the advanced settings
6. Deploy

## Notes

- The vector database will be stored in the cloud instance's filesystem
- For persistent storage across deployments, consider using cloud storage services
- The app uses HuggingFace embeddings which may require internet access