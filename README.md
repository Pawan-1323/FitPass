# FitPass – Gym Membership Management System

**Case Study No. 135 | Python and Object-Oriented Programming**

## Project Overview

FitPass is a menu-driven Python application that helps gym owners register members, manage membership plans, track expiry dates, freeze and renew memberships, and maintain records. It uses JSON file handling to retain data after the program closes.

## Features

- Add members with automatically generated membership IDs starting from 1001.
- View all members and search by ID or name.
- Select Monthly, Quarterly or Annual membership plans.
- Automatically calculate expiry dates, membership status and remaining days.
- Freeze and renew memberships with input validation.
- Delete members with confirmation and display the total member count.
- Save and reload records using JSON.
- Run built-in typical, boundary and invalid test cases.

## Membership Plans

| Plan | Duration | Price |
| --- | ---: | ---: |
| Monthly | 30 days | ₹1,200 |
| Quarterly | 90 days | ₹3,240 |
| Annual | 360 days | ₹11,000 |

## Technologies Used

- Python 3.7 or later
- Object-Oriented Programming (OOP)
- `datetime` – date calculations
- `json` – persistent data storage
- `pathlib` – file path management
- Command Line Interface (CLI)

No external libraries are required.

## Project Structure

```text
FitPass/
├── fitpass.py       # Main Python source code
├── members.json     # Automatically generated membership records
└── README.md        # Project documentation
```

## Installation and Execution

1. Place `fitpass.py` in your project folder.
2. Open the folder in VS Code or a terminal.
3. Run the following command:

```bash
python3 fitpass.py
```

On Windows, you can also use `python fitpass.py` if Python is configured in PATH.

The program creates `members.json` automatically when records are saved. No manual setup of this file is necessary.

## Main Menu

```text
====================================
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
10. Run Case Study Tests
====================================
```

To register a member, select option 1, enter a name, choose a plan and enter a start date in YYYY-MM-DD format (or leave it blank for today). Use the generated member ID for freezing, renewal, status checks and deletion.

## Membership Rules

- Each month is treated as 30 days.
- Membership status is calculated dynamically: Not Started, Active, Frozen or Expired.
- The expiry date is the first inactive day.
- Only active memberships can be frozen, once per member, for 1–30 whole days.
- Freezing extends the expiry date by the freeze duration.
- Renewal before expiry adds the plan duration to the existing expiry date.
- Renewal on or after expiry starts a new period from the renewal date.
- Renewal before the membership starts is refused.
- Remaining days represent calendar days until expiry, including any remaining freeze period.

## Source Code Overview

| Class / Function | Purpose |
| --- | --- |
| `MembershipPlan` | Stores plan name, duration and price. |
| `Member` | Stores individual member information and membership operations. |
| `status()` | Calculates membership status for a given date. |
| `is_active()` | Checks whether a membership is active. |
| `days_left()` | Calculates remaining calendar days. |
| `freeze()` | Validates and freezes a membership. |
| `renew()` | Extends or restarts a membership. |
| `details()` / `__str__()` | Formats member information. |
| `save_members()` | Saves records and the next unused ID to JSON. |
| `load_members()` | Recreates member objects from saved records. |
| `get_member()` | Retrieves a member by ID. |
| `run_tests()` | Executes fixed-date test cases. |
| `main()` | Controls the interactive menu. |

## Project Workflow

```text
Start → Load saved records → Display menu
      → Accept input → Validate and process operation
      → Save changes (if applicable) → Return to menu
      → Exit and save records
```

## Testing

Select option 10 to run the built-in tests. Test objects are separate from actual member records.

| Test scenario | Expected result |
| --- | --- |
| Freeze for 10 days | Accepted |
| Check status during freeze | Frozen |
| Freeze a second time | Rejected |
| Freeze for 30 days | Accepted |
| Freeze for 31 or 0 days | Rejected |
| Freeze expired membership | Rejected |
| Renew before expiry | Existing expiry extended |
| Renew after expiry | New membership period starts |

## Python Concepts Demonstrated

Classes, objects, constructors, class and instance variables, instance methods, encapsulation, object relationships, dictionaries, loops, conditional statements, exception handling, file handling, f-strings and assertions.

## Limitations and Future Scope

FitPass is a single-user educational prototype. JSON records are not encrypted, there is no authentication or payment processing, and membership history is not maintained. A member cannot freeze again after renewal or switch plans through the menu. Future improvements could include a graphical interface, SQLite database, attendance tracking, payment management and expiry reminders.

## Conclusion

FitPass demonstrates how Python and object-oriented programming can solve a practical gym membership management problem through automated date calculations, interactive operations and persistent data storage.
