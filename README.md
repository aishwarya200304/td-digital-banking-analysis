# TD digital banking — what the numbers mean for support

I picked TD because I am applying to large Canadian banks and I wanted to understand the scale behind the app on my phone.

28 million clients. 13 million+ active mobile users in Canada and the U.S. In Canada alone, 8.8 million people used the app in fiscal 2025, opening it more than 2 billion times — about 22 times a month.

That last number stayed with me. Banking is not a once-a-month task anymore. If login, authentication or a payment fails, it fails inside someone's normal day, often more than once.

## What I did
- Pulled public figures from TD's 2025 annual report and TD's JD Power mobile satisfaction release
- Put the KPIs in a small dataset (`data/td_kpis.csv`)
- Wrote SQL checks and a short Python script (`src/`)
- Made an Excel KPI sheet and one chart (`output/`)

## My takeaway
Support for a bank like this is mostly digital-journey support: sign-in, authentication, payments, account access. The fix has to be fast, but the note has to be clean too, because the same defect will create repeat contacts very quickly at this volume.

Public data only. No internal TD information.

## The unique part: what if 1% fails?

8.8 million mobile users in Canada. If only 1% hit a login or payment issue in a month, that is 88,000 people. With repeat contacts, roughly 110,000 support contacts from one small defect.

I built a small simulator (`src/simulator.py`) so anyone can change the failure rate and repeat-contact rate and see the support volume. That is why I care about root cause and clean escalation notes: at this scale, small problems are never small.
