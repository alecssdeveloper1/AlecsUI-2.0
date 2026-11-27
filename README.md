<div align="center">

# AlecsUI 2.0

### Rebuild alpha · Read-only first · FastAPI

[![Tests](https://github.com/alecssdeveloper1/AlecsUI-2.0/actions/workflows/tests.yml/badge.svg)](https://github.com/alecssdeveloper1/AlecsUI-2.0/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-GPL--3.0-16a34a?style=for-the-badge&logo=gnu&logoColor=white)](LICENSE)
[![Alpha](https://img.shields.io/badge/Status-Alpha-f59e0b?style=for-the-badge)](docs/ROADMAP.md)

**RO:** Reconstrucția AlecsUI începe cu o fundație API în mod citire și validare strictă a configurației.
**EN:** AlecsUI's rebuild starts with a read-only API foundation and strict configuration validation.

[Română](#română) · [English](#english)

</div>

---

## Română

AlecsUI 2.0 este o rescriere aflată în stadiu alpha a panoului AlecsUI 1.9.7. Proiectul începe cu o fundație backend testabilă. În stadiul actual **nu modifică serverul**: nu instalează pachete, nu schimbă firewall-ul, nu creează utilizatori și nu repornește servicii.

### Ce include alpha

- API FastAPI cu endpoint de sănătate.
- Inventar în mod citire pentru o listă fixă de servicii systemd.
- Model strict și endpoint pentru validarea configurației AlecsUI 2.0.
- Scanner preliminar, în mod citire, pentru un subset JSON AlecsUI 1.9.7.
- Teste automate și GitHub Actions pentru Python 3.11 și 3.12.

### Instalare pentru dezvoltare

Necesită Python 3.11+. Pentru verificarea reală a serviciilor este necesar Linux cu systemd.

```bash
git clone https://github.com/alecssdeveloper1/AlecsUI-2.0.git
cd AlecsUI-2.0
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn alecsui.main:app --host 127.0.0.1 --port 8765 --reload
```

Deschide `http://127.0.0.1:8765/docs`. API-ul ascultă doar pe localhost în exemplul de mai sus.

### Endpointuri

| Metodă | Rută | Scop |
|---|---|---|
| GET | `/health` | Verifică dacă API-ul răspunde |
| GET | `/api/v1/services` | Inventariază serviciile din catalogul fix |
| POST | `/api/v1/config/validate` | Validează modelul de configurare 2.0 |
| POST | `/api/v1/compatibility/scan` | Scanează un obiect JSON fără să îl aplice |
| GET | `/docs` | Documentație OpenAPI interactivă |

### Limită de compatibilitate

Scannerul de compatibilitate este preliminar. Nu am inclus încă exemple reale ale schemei de configurare 1.9.7, așa că raportul nu dovedește compatibilitatea completă, nu importă configurații și marchează câmpurile necunoscute pentru verificare manuală. **Nu este un utilitar de migrare.**

### Siguranță

Software alpha, doar pentru dezvoltare locală și VM-uri izolate. Nu îl expune pe internet și nu îl folosi pentru administrarea producției. Autentificarea, permisiunile, protecțiile CSRF, jurnalul de audit și helperul privilegiat separat nu sunt implementate.

Vezi [foaia de parcurs](docs/ROADMAP.md), [arhitectura](docs/ARCHITECTURE.md) și [politica de securitate](SECURITY.md).

---

## English

AlecsUI 2.0 is an alpha rewrite of the AlecsUI 1.9.7 panel. It starts with a testable backend foundation. The current version **does not modify the server**: it does not install packages, change firewall rules, create users, or restart services.

### Alpha scope

- FastAPI health endpoint.
- Read-only inventory for a fixed systemd service allowlist.
- Strict model and endpoint for AlecsUI 2.0 configuration validation.
- Preliminary read-only scanner for a subset of AlecsUI 1.9.7 JSON configuration.
- Automated tests and GitHub Actions for Python 3.11 and 3.12.

### Development setup

Requires Python 3.11+. Linux with systemd is needed for real service discovery.

```bash
git clone https://github.com/alecssdeveloper1/AlecsUI-2.0.git
cd AlecsUI-2.0
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
uvicorn alecsui.main:app --host 127.0.0.1 --port 8765 --reload
```

Open `http://127.0.0.1:8765/docs`. The example binds to localhost only.

### Compatibility boundary

The compatibility scanner is preliminary. Representative AlecsUI 1.9.7 configuration samples have not yet been added, so its report does not prove full compatibility, never imports settings, and flags unknown fields for manual review. **It is not a migration utility.**

### Security

Alpha software for local development and isolated VMs only. Do not expose it to the internet or use it to administer production systems. Authentication, authorization, CSRF protections, audit logging, and a separate privileged helper are not implemented.

See the [roadmap](docs/ROADMAP.md), [architecture](docs/ARCHITECTURE.md), and [security policy](SECURITY.md).

---

<div align="center">

### Alecs · [@alecssdeveloper1](https://github.com/alecssdeveloper1)

### ☕ Susține proiectul / Support the project

[![Wise](https://img.shields.io/badge/Wise-Donează-9FE870?style=for-the-badge&logo=wise&logoColor=black)](https://wise.com/pay/me/alexandrup104)
[![Revolut](https://img.shields.io/badge/Revolut-Donează-0075EB?style=for-the-badge&logo=revolut&logoColor=white)](https://revolut.me/alecss12)

### 📞 Contact

[![WhatsApp](https://img.shields.io/badge/WhatsApp-+40_732_159_658-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://wa.me/40732159658)
[![Telegram](https://img.shields.io/badge/Telegram-@alecss12-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/alecss12)

**AlecsUI 2.0 · GPL-3.0 · Alpha**

</div>
