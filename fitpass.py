from datetime import date, timedelta
import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name('members.json')


class MembershipPlan:
    def __init__(self, name, months, price):
        self.name = name
        self.months = months
        self.price = price
        self.duration = months * 30


plans = {
    '1': MembershipPlan('Monthly', 1, 1200),
    '2': MembershipPlan('Quarterly', 3, 3240),
    '3': MembershipPlan('Annual', 12, 11000)
}


class Member:
    member_count = 0

    def __init__(self, member_id, name, plan, start_date):
        self.member_id = member_id
        self.name = name
        self.plan = plan
        self.start_date = start_date
        self.expiry_date = start_date + timedelta(days=plan.duration)
        self.freeze_start = None
        self.freeze_end = None
        Member.member_count += 1

    def status(self, on_date):
        if on_date < self.start_date:
            return 'Not Started'
        if on_date >= self.expiry_date:
            return 'Expired'
        if self.freeze_start is not None:
            if self.freeze_start <= on_date < self.freeze_end:
                return 'Frozen'
        return 'Active'

    def is_active(self, on_date):
        return self.status(on_date) == 'Active'

    def days_left(self, on_date):
        return max(0, (self.expiry_date - on_date).days)

    def freeze(self, days, on_date):
        if not self.is_active(on_date):
            print('Freeze refused: Membership is not active.')
            return False
        if self.freeze_start is not None:
            print('Freeze refused: Freeze already used.')
            return False
        if type(days) != int or not 1 <= days <= 30:
            print('Freeze refused: Enter 1 to 30 whole days.')
            return False
        self.freeze_start = on_date
        self.freeze_end = on_date + timedelta(days=days)
        self.expiry_date += timedelta(days=days)
        print('Membership frozen successfully.')
        return True

    def renew(self, on_date):
        if on_date < self.start_date:
            print('Renewal refused: Membership has not started.')
            return False
        if on_date >= self.expiry_date:
            self.start_date = on_date
            self.expiry_date = on_date
        self.expiry_date += timedelta(days=self.plan.duration)
        print('Membership renewed successfully.')
        return True

    def details(self, on_date):
        return (f'ID: {self.member_id}\nName: {self.name}\n'
                f'Plan: {self.plan.name} (Rs. {self.plan.price})\n'
                f'Start date: {self.start_date}\nExpiry date: {self.expiry_date}\n'
                f'Status: {self.status(on_date)}\nDays left: {self.days_left(on_date)}')

    def __str__(self):
        return self.details(date.today())


def save_members(members, next_id):
    records = []
    for m in members.values():
        records.append({
            'id': m.member_id, 'name': m.name, 'plan': m.plan.name,
            'start': str(m.start_date), 'expiry': str(m.expiry_date),
            'freeze_start': str(m.freeze_start) if m.freeze_start else None,
            'freeze_end': str(m.freeze_end) if m.freeze_end else None
        })
    temporary = DATA_FILE.with_suffix('.tmp')
    temporary.write_text(json.dumps({'next_id': next_id, 'members': records}, indent=4), encoding='utf-8')
    temporary.replace(DATA_FILE)


def load_members():
    members = {}
    Member.member_count = 0
    if not DATA_FILE.exists():
        return members, 1001
    data = json.loads(DATA_FILE.read_text(encoding='utf-8'))
    for record in data['members']:
        plan = next(p for p in plans.values() if p.name == record['plan'])
        m = Member(record['id'], record['name'], plan, date.fromisoformat(record['start']))
        m.expiry_date = date.fromisoformat(record['expiry'])
        if record['freeze_start']:
            m.freeze_start = date.fromisoformat(record['freeze_start'])
            m.freeze_end = date.fromisoformat(record['freeze_end'])
        members[m.member_id] = m
    return members, data['next_id']


def get_member(members):
    member_id = int(input('Enter member ID: '))
    member = members.get(member_id)
    if member is None:
        print('Member not found.')
    return member
def main():
    try:
        members, next_id = load_members()
    except (OSError, ValueError, KeyError, TypeError, StopIteration) as error:
        print('Cannot load saved records:', error)
        return

    while True:
        print('''\n====================================
 FITPASS - GYM MANAGEMENT SYSTEM
====================================
1. Add New Member
2. View All Members
3. Search Member
4. Freeze Membership
5. Renew Membership
6. Check Membership Status
7. Delete Member
8. Total Members
9. Exit
====================================''')
        choice = input('Enter your choice: ').strip()
        today = date.today()
        try:
            if choice == '1':
                name = input('Enter member name: ').strip()
                if not name:
                    print('Name cannot be empty.')
                    continue
                for key, plan in plans.items():
                    print(key, plan.name, '- Rs.', plan.price)
                plan = plans.get(input('Select plan: ').strip())
                if plan is None:
                    print('Invalid plan.')
                    continue
                start = input('Start date (YYYY-MM-DD, blank for today): ').strip()
                start = date.fromisoformat(start) if start else today
                m = Member(next_id, name, plan, start)
                members[next_id] = m
                next_id += 1
                save_members(members, next_id)
                print('Member added successfully!')
                print(m)
            elif choice == '2':
                if not members:
                    print('No members registered.')
                for m in members.values():
                    print('\n' + str(m))
            elif choice == '3':
                query = input('Enter ID or name: ').strip().lower()
                results = [m for m in members.values() if query and (query == str(m.member_id) or query in m.name.lower())]
                if not results:
                    print('Member not found.')
                for m in results:
                    print('\n' + str(m))
            elif choice in ('4', '5', '6', '7'):
                m = get_member(members)
                if m is None:
                    continue
                if choice == '4':
                    days = int(input('Enter freeze days (1-30): '))
                    if m.freeze(days, today):
                        save_members(members, next_id)
                        print(m)
                elif choice == '5':
                    if m.renew(today):
                        save_members(members, next_id)
                        print(m)
                elif choice == '6':
                    print(m)
                elif choice == '7':
                    if input('Confirm deletion (y/n): ').lower() == 'y':
                        del members[m.member_id]
                        Member.member_count -= 1
                        save_members(members, next_id)
                        print('Member deleted.')
            elif choice == '8':
                print('Total registered members:', Member.member_count)
            elif choice == '9':
                save_members(members, next_id)
                print('Thank you for using FitPass!')
                break
            else:
                print('Invalid choice.')
        except ValueError:
            print('Invalid input. Check the number or date format.')
        except OSError as error:
            print('Unable to save data:', error, 'Changes may be unsaved.')


if __name__ == '__main__':
    main()
