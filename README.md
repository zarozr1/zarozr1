# Follow-Up Desk

One page for following up on cheques, invoices, cash, purchasing and daily work. `index.html` is the whole app and runs in two places:

- **Online (claude.ai page)**: Claude reads any file you upload and fills in the records. Records are kept in the page's private database, so they follow you between devices.
- **Offline (open `index.html` in a browser)**: records stay in that browser. Excel, CSV and JSON imports match columns by their headings, without AI. PDFs, photos, Word files and typed messages need the online version.

## Screens
- **Today**: what is late, due today and due in the next 7 days, plus cheques to pay and collect by due date.
- **Finance**: cash now, expected cash for 8 weeks, profit by category, spending against monthly budgets, sales tax, the last 6 months, and unpaid invoices by days late.
- **Invoices**: customer invoices and supplier bills. "Record payment" adds a cash book item; part payments reduce the balance and the invoice closes when fully paid.
- **Cash book**: money that actually moved. Bank statements with separate debit and credit columns can be uploaded.
- **Cheques**, **Purchasing**, **Daily work**: search, quick filters, one-button next step, and a full status list. Status changes, edits, deletes and imports can be undone for a few seconds.

## Filling in from a file
Drop a file anywhere, choose files, or paste text or a picture.

- **Spreadsheets**: Claude sees the first rows of each sheet and a short list of repeated values, and decides what each column means. The page then copies the values itself, so amounts and long sheets stay exact. If Claude is unavailable, headings (English or Arabic) are matched instead.
- **PDF, photos, Word, text**: Claude reads the content and proposes records. PDFs are read up to 20 pages.
- Nothing is saved until you check it. Records missing a needed detail or already in your list are unticked, and uncertain fields are marked.
- Old `.xls` and `.doc` files must first be saved as `.xlsx` and `.docx`.

## How the finance figures work
- Cash = starting balance (Settings) + cash book items from that day on. Clearing a cheque or paying a purchase does not move cash until it is added to the cash book; the app offers this each time.
- Forecast = cash + unpaid invoices, bills and open cheques on their due dates. Late customer money is left out. A cheque whose "Linked purchase or invoice" names an invoice is not counted twice.
- Profit = invoices and bills by invoice date without tax + cash book items that do not pay an invoice. Sales tax payments, loans, owner money and transfers are excluded.
- This is a management view in one currency. It is not double-entry accounting and does not produce statutory accounts or tax returns.

## Settings
Currency, your company name (helps Claude tell cheques you pay from cheques you collect), backup, and CSV files for Excel. To restore a backup or move records between versions, upload the backup file.

## Online page
The page needs these claude.ai capabilities: `db`, `user`, `downloads`, `sample` with `images`. PDFs are opened with pdf.js 3.11.174 from cdnjs.
