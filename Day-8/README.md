# Sweet Crumbs Home Bakery — Day 8 Multi-Agent Team

This version adapts the uploaded Day 8 Foodie's Hub multi-agent project to
**Sweet Crumbs Home Bakery**.

## Project files

- `app.py` — terminal interface and owner approval resume flow
- `team.py` — supervisor and LangGraph workflow
- `agents.py` — Sales & Support, Marketing, Owner Approval, Operations
- `tools.py` — Groq LLM, menu tools, FAQ lookup and CSV order storage
- `graph.py` — the earlier single-order workflow; `app.py` uses `team.py`
- `orders.csv` — starter order CSV
- `test.csv` — example test prompts

## Confirmed bakery menu

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 each |

Other confirmed details:
- Eggless versions are available at the same price.
- Regular orders require 24 hours' advance notice.
- Every complete order is subject to owner approval.

Unconfirmed details such as delivery, payment methods, cancellation rules and
opening hours are deliberately not invented. The FAQ tool directs customers
to the owner for those questions.

## Multi-agent workflow

1. **Supervisor** routes customer messages to Sales & Support and messages
   beginning with `Owner:` to Marketing.
2. **Sales & Support** answers menu/policy questions and gathers order details.
3. A complete order pauses at **Owner Approval**.
4. If approved, **Operations** saves it to `data/orders.csv` and generates an
   invoice.
5. If rejected, the order is not saved.
6. **Marketing** drafts a social media post for the owner to review.

## Setup

Use Python 3.10 or newer. From this project folder:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Run the Day 8 multi-agent application:

```bash
python app.py
```

## Example prompts

Customer order (all required details included):

```text
My name is Ravi. I need 2 Plum Cakes and 6 eggless Cupcakes for pickup tomorrow at 5 PM.
```

Menu question:

```text
Do you have eggless Chocolate Cake? What is its price?
```

Owner marketing request:

```text
Owner: Write an Instagram caption introducing our Plum Cake.
```

## Important implementation notes

- The 24-hour advance-notice rule is included in the agent instructions and FAQ,
  but this version does not programmatically validate the difference between
  the current time and requested pickup time.
- `InMemorySaver` stores checkpoints only while the Python process is running;
  it is not restart-safe persistent storage.
- Orders are saved only after owner approval.
- This is a terminal prototype. It does not include a Telegram bot, website,
  delivery booking, or production authentication.
