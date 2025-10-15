# Deployment Guide - Meta Ad Variation Generator

## Architecture

**Frontend & Backend:** Flask web application with Supabase authentication
**Database:** Supabase PostgreSQL (us-east-1)
**Hosting:** DigitalOcean App Platform
**Storage:** Supabase Storage (future enhancement)

---

## Supabase Configuration

**Project:** meta-ad-variation-generator
**Project ID:** rpkiqfolbdybuzgxbjcu
**Region:** us-east-1
**URL:** https://rpkiqfolbdybuzgxbjcu.supabase.co

### Database Schema

Tables created:
- `user_profiles` - User account information and credits
- `ad_uploads` - Uploaded ad images
- `ad_analyses` - AI analysis results
- `ad_variations` - Generated variations
- `usage_logs` - Credit usage tracking

### Authentication

Supabase Auth is enabled with:
- Email/password authentication
- Row Level Security (RLS) policies
- Automatic user profile creation on signup
- 10 free credits per new user

---

## Environment Variables

Required environment variables for deployment:

```bash
GEMINI_API_KEY=AIzaSyC4dmYHb3q7YmliuwzUIE4FxGnmQXpY2wY
SUPABASE_URL=https://rpkiqfolbdybuzgxbjcu.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
SECRET_KEY=<generate-random-secret-key>
```

---

## DigitalOcean App Platform Deployment

### Prerequisites

1. DigitalOcean account with API access
2. GitHub repository (optional, can deploy from local)
3. Environment variables configured

### App Configuration

**Instance Type:** Basic (XXS)
**Region:** NYC
**Runtime:** Python 3.12
**Build Command:** `pip install -r requirements.txt`
**Run Command:** `gunicorn --bind 0.0.0.0:$PORT app_auth:app`

### Deployment Steps

1. **Create App from Spec:**
   ```bash
   # Using doctl CLI
   doctl apps create --spec .do/app.yaml

   # Or deploy via DigitalOcean MCP
   # Use mcp__digitalocean__apps-create-app-from-spec
   ```

2. **Set Environment Variables:**
   - GEMINI_API_KEY
   - SUPABASE_URL
   - SUPABASE_KEY
   - SECRET_KEY

3. **Deploy:**
   The app will auto-deploy on push to main branch (if GitHub connected)
   Or manually trigger deployment via dashboard

4. **Access:**
   Your app will be available at: `https://your-app-name.ondigitalocean.app`

---

## Cost Breakdown

### Supabase
- **Project:** $10/month
- **Database:** PostgreSQL 17
- **Free tier includes:** 500MB storage, 2GB bandwidth

### DigitalOcean App Platform
- **Basic XXS:** $5/month
- **Includes:** 512MB RAM, 1 vCPU
- **Good for:** Up to 100 concurrent users

### Gemini API
- **Analysis:** ~$0.001 per image
- **Image Generation:** ~$0.04 per variation
- **Example:** 100 images with 3 variations = $12

**Total Monthly Cost:** ~$15 + usage-based Gemini API costs

---

## Features

### Authentication & Authorization
- ✅ Email/password signup & login
- ✅ JWT-based session management
- ✅ Row-level security (users only see their own data)
- ✅ Credit-based usage system (10 free credits)

### Core Functionality
- ✅ Upload winning Meta ads
- ✅ AI-powered ad analysis using Gemini
- ✅ 9-dimensional variation generation
- ✅ High-quality image generation
- ✅ Download generated variations

### Database Features
- ✅ User profiles with credit tracking
- ✅ Ad upload history
- ✅ Analysis storage
- ✅ Variation tracking
- ✅ Usage logs

---

## API Endpoints

### Authentication
- `POST /api/signup` - Create new account
- `POST /api/login` - Login
- `POST /api/logout` - Logout
- `GET /api/profile` - Get user profile

### Core Features
- `POST /api/upload` - Upload ad image
- `POST /api/analyze` - Analyze uploaded ad
- `POST /api/generate` - Generate variations
- `GET /api/history` - Get generation history

### Health Check
- `GET /health` - Application health status

---

## Testing Locally

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

3. **Run the application:**
   ```bash
   python app_auth.py
   ```

4. **Access:**
   Open http://localhost:5000

---

## Database Migrations

Database schema is managed through Supabase migrations:

```bash
# Applied migration: initial_schema_setup
# Location: database_schema.sql
```

To apply new migrations:
```python
# Use Supabase MCP tool
mcp__supabase__apply_migration(
    project_id='rpkiqfolbdybuzgxbjcu',
    name='migration_name',
    query='SQL query here'
)
```

---

## Monitoring & Maintenance

### Supabase Dashboard
- Monitor database usage
- View authentication logs
- Check API quotas
- Manage users

### DigitalOcean Dashboard
- View application logs
- Monitor resource usage
- Scale instances
- Configure domains

### Logs Access
```bash
# Via doctl
doctl apps logs <app-id>

# Via DigitalOcean dashboard
Apps > Your App > Runtime Logs
```

---

## Scaling

### Horizontal Scaling
- Increase instance count in app.yaml
- Load balancer automatically configured

### Vertical Scaling
- Upgrade instance size (XXS → XS → S → M)
- More RAM for concurrent image generation

### Database Scaling
- Upgrade Supabase plan for more storage
- Add read replicas for heavy read loads

---

## Security Best Practices

1. **Never commit .env file** - Already in .gitignore
2. **Rotate SECRET_KEY** - Generate new random key for production
3. **Enable HTTPS** - Automatic on DigitalOcean App Platform
4. **Use Row Level Security** - Already configured in database
5. **Rate limiting** - Consider adding for production
6. **Monitor usage** - Track API costs and credit usage

---

## Troubleshooting

### Common Issues

**Problem:** Database connection errors
**Solution:** Check SUPABASE_URL and SUPABASE_KEY are set correctly

**Problem:** Image generation fails
**Solution:** Verify GEMINI_API_KEY is valid and has quota

**Problem:** 500 errors on deployment
**Solution:** Check application logs for Python errors

**Problem:** Authentication not working
**Solution:** Ensure Supabase Auth is enabled in dashboard

---

## Next Steps

1. ✅ Deploy to DigitalOcean App Platform
2. ⏳ Test end-to-end flow
3. ⏳ Add custom domain
4. ⏳ Set up monitoring/alerts
5. ⏳ Implement Supabase Storage for images
6. ⏳ Add payment integration for credit purchases
7. ⏳ Create admin dashboard

---

## Support

For issues or questions:
- Check application logs
- Review Supabase dashboard
- Contact support@digitalocean.com
- Check Gemini API status
