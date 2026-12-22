# WIFI DE — MikroTik Management Portal (starter)

This is the first safe foundation for a personal, multi-router management portal.

## Included
- FastAPI backend and SQLAlchemy database
- Router inventory (add/list/update/delete)
- Voucher inventory (create/list; status tracking)
- Customer/session inventory
- Dashboard summary
- Monitoring and backup integration placeholders
- Payment integration placeholder (no payment provider or secrets configured)
- Basic responsive admin page

## Important deployment/security notes
1. Do not expose MikroTik API ports (8728/8729) directly to the public internet.
2. For cloud hosting, connect routers through WireGuard VPN or use a router-initiated secure agent tunnel.
3. Create a dedicated MikroTik user with only the permissions required by the features you enable.
4. Keep router passwords, API tokens, payment keys and database credentials in environment variables, never in source code.
5. The router API adapter is intentionally a placeholder. Live monitoring, remote changes and backups are not marked as operational until a secure transport and RouterOS-version-specific implementation are configured.
6. Payment integration is a placeholder. Use a supported payment provider's official hosted checkout/webhook flow; never store card details.

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # Windows
# cp .env.example .env   # Linux/macOS

uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000

The default database is SQLite for local development. Set `DATABASE_URL` to PostgreSQL for deployment.

## First implementation sequence
1. Add your router records in the portal.
2. Establish private connectivity (prefer WireGuard) between the server and each router.
3. Implement and test the RouterOS adapter separately for RouterOS 6.49 and 7.x.
4. Enable monitoring, voucher provisioning, bandwidth profiles and backups only after API permissions and connectivity are verified.
5. Add payment provider credentials and webhook verification only after choosing the provider.
