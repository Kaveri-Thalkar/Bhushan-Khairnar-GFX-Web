# Bhushan Khairnar GFX Website

Website for Bhushan Khairnar Graphics (Founder & CEO: Bhushan Khairnar, started in 2023).

## Features
- Orange, yellow and white design with animations
- English and Marathi language button
- Design gallery, special offers, courses and founder section
- Order form that saves customer orders
- Admin page to view orders
- YouTube, Instagram, WhatsApp and Telegram links

## Technology
| Part | Used |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python standard library |
| Database | SQLite (`orders.db`, created automatically) |

Folders: `frontend/` (HTML), `backend/app.py` (Python), `database/schema.sql` (table). `orders.db` is created in `database/`.

## How to run
1. Install Python 3.9 or newer.
2. Open a terminal in the folder that holds `frontend`, `backend` and `database`.
3. Set your own secret admin key and start the server.

Windows PowerShell:

    $env:ADMIN_KEY="your-long-secret"; python backend/app.py

Mac or Linux:

    ADMIN_KEY=your-long-secret python3 backend/app.py

4. Website: http://localhost:3000
5. Orders: http://localhost:3000/admin

Press `Ctrl+C` to stop the server.

## Settings
| Name | Purpose | Default |
|---|---|---|
| `ADMIN_KEY` | Password for viewing orders | none (orders stay locked) |
| `PORT` | Server port | 3000 |
| `HOST` | Use `0.0.0.0` when hosting online | 127.0.0.1 |

## Changing prices
Update the price in both `backend/app.py` (`PRICES`) and `frontend/index.html`.

## API
| Method | Path | Purpose |
|---|---|---|
| POST | `/api/orders` | Save an order (`item`, `name`, `phone`) |
| GET | `/api/orders` | List orders (needs the `x-admin-key` header) |

## Important
- Payments are not verified automatically. Check your UPI app before delivering.
- `orders.db` contains customer names and phone numbers. Keep it private and back it up.
- Online hosting needs Python support, HTTPS and permanent storage.

## Contact
Phone: +91 86004 68169
YouTube: https://www.youtube.com/@BhushanKhairnargfx
