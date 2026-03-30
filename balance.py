class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False

    def get_balance(self):
        balance = 0
        for item in self.ledger:
            for key, value in item.items():
                if key == 'amount':
                    balance += value
        return balance

    def transfer(self, amount, destination):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {destination.name}') # {destination}
            destination.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False

    def check_funds(self, amount):
        if (self.get_balance() - amount) < 0:
            return False
        else: 
            return True

    def __str__(self):
        star = '*'
        length = len(self.name)
        if not length % 2:
            star_num = (30 - length) / 2
            starline = int(star_num) * star 
            header = f'{starline}{self.name}{starline}\n'
        else:
            star_start = int(0.5 + ((30 - length) / 2))
            star_end = int(-0.5 + ((30 - length) / 2))
            header = f'{star_start * star}{self.name}{star_end * star}\n'

        lines = ''
        desc = ''
        amount = ''
        for item in self.ledger:
            for key, value in item.items():
                
                if key == 'description':
                    if len(value) > 23:
                        desc = value[0:23]
                    else:
                        desc = str(value)
                        
                if key == 'amount':
                    amount = str(value)
                    if isinstance(value, int):
                        amount += '.00'
                    elif amount[-2] == '.':
                        amount += '0'
                    else:
                        amount
                spaces = 30 - len(desc) - len(amount)
                line = desc + spaces * ' ' + amount
            lines += line + '\n'
        total = self.get_balance()  
        if isinstance(total, int):
            total = str(total) + '.00'   

        return f'{header}{lines}Total: {total}'


def create_spend_chart(categories):
    title = 'Percentage spent by category\n'
    idiom = 'o'
    list_spend = []
    longest_name = ''
    for category in categories:
        if len(category.name) > len(longest_name):    
            longest_name = category.name
        sum_cat_spend = 0
        for item in category.ledger:
            for key, value in item.items():
                if key == 'amount' and value < 0:
                    sum_cat_spend += abs(value)
            
        list_spend.append({'category': category.name,'sum_spend': sum_cat_spend})

    sum_spend = 0
    list_single_sums = []
    for listing in list_spend:
        for key, value in listing.items():
            if key == 'sum_spend':
                list_single_sums.append(value)
                sum_spend += value 
    
    percentages = []
    for listing in list_spend:
        for key, value in listing.items():
            if key == 'category':
                name = value
            if key == 'sum_spend':
                percent = (value / sum_spend) * 100
                round_percent = round(percent, -1)
                if round_percent > percent:
                    round_percent -= 10  
                percentages.append({'category': name, 'percent' : round_percent})

    # Print the chart
    chart = ''
    for line in reversed(range(0, 110, 10)):
        if len(str(line)) == 1:
            line_str = f'  {line}|'
        elif len(str(line)) == 2:
            line_str = f' {line}|'
        else:
            line_str = f'{line}|'

        for position in percentages:
            for key, value in position.items():
                if key == 'percent':
                    if value >= line:
                        line_str += f' {idiom} '
                    else:
                        line_str += '   '
        chart += line_str + ' \n'
    
    stripped_line = ' ' * 4
    for i in list_spend:
        stripped_line += '-' * 3
    stripped_line += '-\n'
    # labels
    x_labels = ''
    for char in range(len(longest_name)):
        char_line = '    '
        for position in percentages:
            for key, value in position.items():
                if key == 'category':
                    try:
                        char_line += f' {value[char]} '
                    except:
                        char_line += '   '
        # do not print a newline for the last line
        if char != len(longest_name) - 1:        
            x_labels += char_line + ' \n'
        else:
            x_labels += char_line + ' '

    return title + chart + stripped_line + x_labels

            
food = Category('Food')
clothing = Category('Clothing')
tesla = Category('Auto')
cats = Category('Cat') 

food.deposit(100, 'initial deposit')
clothing.deposit(100, 'initial deposit')
tesla.deposit(100, 'initial deposit')
food.withdraw(60, 'groceries')
clothing.withdraw(20, 'tshirt')
tesla.withdraw(10, 'charging')
cats.withdraw(10, 'meat and fish')

print(create_spend_chart([food, clothing, tesla, cats]))
