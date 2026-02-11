from datetime import datetime

class Finance:
    def __init__(self):
        self.expenses = []
        self.revenues = []
        self.debtors = []
        self.creditors = []

    def add_expense(self, amount):
        self.expenses.append(float(amount))

    def add_revenue(self, amount):
        self.revenues.append(float(amount))

    def add_debtor(self, name, amount, date):
        self.debtors.append({
            "name": name,
            "amount": float(amount),
            "date": datetime.strptime(date, "%Y-%m-%d")
        })

    def add_creditor(self, name, amount):
        self.creditors.append({
            "name": name,
            "amount": float(amount)
        })

    def total_expense(self):
        return sum(self.expenses)

    def total_revenue(self):
        return sum(self.revenues)

    def profit(self):
        return self.total_revenue() - self.total_expense()

    def old_debtors(self):
        today = datetime.now()
        old_list = []
        for d in self.debtors:
            if (today - d["date"]).days > 30:
                old_list.append(d)
        return old_list
