# FitPass – Gym Membership Manager Using Classes

**Case Study No. 135**  
**Subject:** Programming Fundamentals with Python  
**Course:** B.Tech CSE (2026–30)

## Analytical Questions and Answers

### Q1. What is the difference between a class variable and an instance variable, and which is used for the member count?

A class variable is defined inside a class but outside its methods. It is shared by all objects of that class. An instance variable belongs to an individual object and stores information specific to that object.

| Class variable | Instance variable |
|---|---|
| Shared by all objects of a class | Separate for each object |
| Usually defined outside methods | Usually initialized inside `__init__()` |
| Example: `Member.member_count` | Example: `self.name`, `self.expiry_date` |

In FitPass, `member_count` is a class variable because the total number of registered members must be shared across all Member objects.

```python
class Member:
    member_count = 0

    def __init__(self, member_id, name, plan, start_date):
        self.member_id = member_id
        self.name = name
        self.plan = plan
        self.start_date = start_date
        Member.member_count += 1
```

This excerpt illustrates the distinction. In the complete application, the count increases when a member is created, decreases when a member is deleted, and is rebuilt when saved records are loaded. Instance variables maintain each member's individual details.

### Q2. Why is it better that the status is calculated from the dates than stored in an attribute?

Membership status changes with time. If the status were stored as a separate attribute, it could become outdated unless the program regularly updated it. Calculating the status dynamically from the start date, expiry date and freeze period ensures that it reflects the supplied date without requiring manual updates.

The FitPass application uses the following method:

```python
def status(self, on_date):
    if on_date < self.start_date:
        return 'Not Started'
    if on_date >= self.expiry_date:
        return 'Expired'
    if self.freeze_start is not None:
        if self.freeze_start <= on_date < self.freeze_end:
            return 'Frozen'
    return 'Active'
```

For example, a monthly membership starting on 1 January 2026 expires on 31 January 2026. On 20 January it is Active (assuming no freeze), while on 31 January it is Expired. No stored status needs to be changed.

Advantages of calculating status dynamically:

- Prevents outdated membership information.
- Avoids storing redundant data.
- Reduces manual errors and improves consistency.
- Automatically reflects updated expiry and freeze dates.
- Allows testing with fixed dates using the `on_date` parameter.

The current implementation treats the expiry date as the first inactive day and includes an additional Not Started status for future memberships. It calculates status from the currently stored dates, not from a complete historical record.

### Q3. What are the main limitations of your solution, and how would you improve it for real-world use?

FitPass is a functional menu-driven Python application that supports registration, searching, freezing, renewal, deletion and persistent JSON storage. However, it has limitations when used in a commercial gym.

| Current limitation | Proposed improvement |
|---|---|
| Terminal-based interface | Develop a graphical interface using Tkinter or a web interface using Flask. |
| Local JSON storage is not ideal for concurrent users or large datasets | Use SQLite for a small local installation or a server database for multi-user access. |
| No authentication or access control | Add secure login and role-based permissions for staff and administrators. |
| No payment processing or billing history | Add payment records, receipts and secure payment integration. |
| No automatic expiry reminders | Add email or SMS notifications before membership expiry. |
| No complete renewal or freeze history | Maintain a transaction history and audit log. |
| No automatic backup or recovery system | Implement regular backups and recovery procedures. |
| No option to change the plan during renewal | Allow plan upgrades or changes with appropriate pricing rules. |
| Member details are stored in readable JSON | Protect personal information with appropriate access controls and secure storage. |

The current program also allows only one freeze per member, even after renewal, and treats every month as 30 days. These choices follow the educational implementation; a real gym could introduce configurable policies if its membership terms require them.

With these improvements, FitPass could become a more secure, scalable and user-friendly gym management system while retaining its existing object-oriented structure.

## Conclusion

FitPass demonstrates the practical use of classes, objects, constructors, class variables, instance variables, instance methods, date calculations and JSON file handling. Dynamic membership status and validation reduce manual errors, while persistent storage allows records to be retained between sessions. The application provides a foundation for a more advanced gym management system.
