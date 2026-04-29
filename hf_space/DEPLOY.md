# 🚀 Hugging Face Space Deployment Instructions

## Quick Deploy

1. **Clone your HF Space:**
```bash
git clone https://huggingface.co/spaces/sameersyed/Defence_FrameWork
cd Defence_FrameWork
```

2. **Copy all files from hf_space folder to your cloned repo:**
```bash
# Copy everything from hf_space folder
```

3. **Push to HF Space:**
```bash
git add .
git commit -m "Deploy ShieldML Security Framework"
git push
```

## Files Included

- `Dockerfile` - Docker configuration for HF Space
- `requirements.txt` - Python dependencies
- `README.md` - Space metadata and description
- `app.py` - Flask application (port 7860)
- `backend/` - All backend modules
- `templates/` - HTML templates
- `static/` - CSS and JavaScript files

## Important Notes

- App runs on port 7860 (HF Space requirement)
- Debug mode disabled for production
- SQLite database will be created automatically
- All features included: chat, image analysis, dataset checking

## Access

After deployment, your app will be available at:
https://huggingface.co/spaces/sameersyed/Defence_FrameWork
