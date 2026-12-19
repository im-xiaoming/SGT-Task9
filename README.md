# Odoo 19 CRM Addons

Two small CRM addons for Odoo 19, run with Docker.

| Addon | What it does |
|---|---|
| `crm_bulk_deal` | Select many contacts and create one deal for each with a wizard (**Contacts → Actions → Create Deals**) |
| `crm_deal_summary` | Live table of deals with amount, notes, event and event location (**CRM → Sales → Summary**) |

## Run

Requires Docker Desktop.

```bash
docker compose up -d odoo1
```

Open http://localhost:8069. On a new setup, create a database named `odoo_1` first.

## Install the addons

```bash
docker compose exec odoo1 /entrypoint.sh odoo -d odoo_1 -i crm_bulk_deal,crm_deal_summary --stop-after-init --no-http
docker compose restart odoo1
```

After changing code, run the same commands with `-u` instead of `-i`.

## Stop

```bash
docker compose stop
```

Data is kept in Docker volumes. Do not run `docker compose down -v`: it deletes the databases.
