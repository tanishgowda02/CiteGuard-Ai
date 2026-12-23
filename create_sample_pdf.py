from fpdf import FPDF

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)

pages = [
    (
        "ApexTech Solutions - Employee & IT Policy Handbook\n\n"
        "Page 1: Work Hours & Remote Work\n\n"
        "Standard core working hours are 10:00 AM to 6:00 PM IST, Monday through Friday. "
        "Employees are eligible for a hybrid work model: 3 days in the Bengaluru office "
        "(Tuesday, Wednesday, Thursday) and 2 days remote (Monday and Friday).\n\n"
        "Full-time remote work requires written approval from both the Reporting Manager "
        "and HR, and is reviewed every 6 months."
    ),
    (
        "Page 2: Leave & Time Off Policy\n\n"
        "Full-time employees receive 18 days of Annual Paid Leave per calendar year, "
        "accrued at 1.5 days per month. Unused annual leave up to 6 days can be carried "
        "forward to the next year.\n\n"
        "Employees also receive 10 days of Sick Leave and 6 days of Casual Leave per year. "
        "Any sick leave exceeding 3 consecutive days requires a valid medical certificate."
    ),
    (
        "Page 3: Expense Reimbursement & Travel\n\n"
        "Employees traveling for approved client work may claim hotel expenses up to "
        "Rs. 5,500 per night in Tier-1 cities (Bengaluru, Mumbai, Delhi) and Rs. 3,500 "
        "per night in other cities. Meal allowance is capped at Rs. 1,200 per day.\n\n"
        "All receipts must be submitted via the Finance Portal within 15 days of travel "
        "completion. Alcohol and personal entertainment expenses are strictly non-reimbursable."
    ),
    (
        "Page 4: IT Security & Data Protection\n\n"
        "Company laptops must use full-disk encryption and auto-lock after 5 minutes of "
        "inactivity. Passwords must be at least 12 characters long and rotated every 90 days.\n\n"
        "Employees are strictly prohibited from uploading confidential client data, source "
        "code, or internal financial documents to unauthorized public AI tools or personal "
        "cloud drives. Security incidents must be reported to security@apextech.internal "
        "within 2 hours of discovery."
    ),
]

for text in pages:
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 8, text)

pdf.output("data/apextech_policy.pdf")
print("Created data/apextech_policy.pdf (4 pages)")