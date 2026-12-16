
# SOFTWARE REQUIREMENTS SPECIFICATION
## VIVA ENTERPRISES MANAGEMENT SYSTEM

# 1. INTRODUCTION

## 1.1 Purpose

The purpose of the proposed VIVA ENTERPRISES Management System is to improve the company's trip recording and billing processes by providing an organized way to record, monitor, and retrieve trip and billing information. It aims to reduce difficulties associated with manual recordkeeping and make it easier to identify billed and unbilled trips.

## 1.2 Scope

The proposed system will focus on trip recording and billing management. It will provide a centralized system for recording daily trip information, monitoring billing status, and retrieving previous records.

The system will include the following functions:

- Recording and managing daily trip information.
- Recording billing information.
- Monitoring billed and unbilled trips.
- Searching and viewing previous trip and billing records.

The system will not cover GPS tracking, automatic retrieval of delivery assignments from Maersk, automatic collection of SOAs, payroll processing, or vehicle maintenance management.

## 1.3 Beneficiary

The primary beneficiary of the proposed system is VIVA ENTERPRISES, a third-party delivery service company established in 2009. The system is intended to assist the Operations Manager, Coordinator, and Office Staff in organizing and monitoring the company's trip recording and billing activities.

## 1.4 Definitions, Acronyms, and Abbreviations

| Term | Definition |
|---|---|
| SRS | Software Requirements Specification |
| Trip Record | Information documenting a delivery trip made by a company truck. |
| Billing | The process of recording and monitoring charges for completed delivery trips. |
| Billed Trip | A completed trip for which billing has already been recorded. |
| Unbilled Trip | A completed trip that has not yet been billed. |
| Operations Manager | The person responsible for overseeing company operations. |
| Coordinator | Personnel responsible for coordinating delivery-related activities. |
| Office Staff | Employees responsible for office documentation and administrative tasks. |

# 2. OVERALL DESCRIPTION

## 2.1 Product Perspective

The proposed VIVA ENTERPRISES Management System is intended to improve the company's existing manual and spreadsheet-based recording processes. Currently, the company uses Microsoft Excel, physical logbooks, notebooks, office computers, and mobile phones to manage operational information.

The proposed system will provide a more organized way of handling trip records and billing information, reducing the need to manually check multiple records.

## 2.2 Product Functions

The system will provide the following major functions:

1. Record and manage daily trip information.
2. Record and manage billing information.
3. Monitor billed and unbilled trips.
4. Search and retrieve previous trip records.
5. View and review billing records.

## 2.3 User Classes and Characteristics

| User | Responsibilities |
|---|---|
| Operations Manager | Oversees daily operations and monitors trip and billing records. |
| Coordinator | Coordinates delivery activities and helps maintain trip information. |
| Office Staff | Handles trip documentation, billing records, and record retrieval. |

## 2.4 Operating Environment

The proposed system will be developed using Python as its programming language. Visual Studio Code (VS Code) will be used as the development environment.

The existing office environment uses computers, Microsoft Excel, physical logbooks, notebooks, and mobile phones for recording and communicating operational information.

## 2.5 Design and Implementation Constraints

- The system must be developed using Python.
- The system must focus on trip recording and billing management.
- The system must address the existing difficulties in organizing and retrieving trip and billing records.
- The system must not include functions outside the agreed project scope, such as GPS tracking, payroll, and vehicle maintenance.

## 2.6 Assumptions and Dependencies

- Authorized company personnel will provide the necessary trip and billing information.
- The Operations Manager, Coordinator, and Office Staff will use the system according to their responsibilities.
- Users will enter accurate and complete information when recording trips and billing transactions.
- The system's records will depend on the information entered by authorized users.
- The company will provide access to the necessary operational information for recording and monitoring purposes.

- 
# 3. FUNCTIONAL REQUIREMENTS

| ID | User Story | Acceptance Criteria |
|---|---|---|
| REQ-01 | As an Office Staff member, I want to record daily trips so that trip information is organized. | Given the user has trip details, when they save the information, then the system records the trip. Error: If required fields are empty, the system displays an error message. |
| REQ-02 | As a Coordinator, I want to view trip records so that I can monitor daily trips. | Given trip records exist, when I open the trip list, then the system displays the records. Error: If no records exist, the system displays a message. |
| REQ-03 | As an Office Staff member, I want to update trip records so that incorrect information can be corrected. | Given a trip record exists, when I edit and save it, then the system updates the record. Error: If the record cannot be found, the system displays an error message. |
| REQ-04 | As an Office Staff member, I want to record billing information so that completed trips have billing records. | Given a completed trip exists, when I enter and save billing details, then the system stores the information. Error: If required details are missing, the system displays an error message. |
| REQ-05 | As an Operations Manager, I want to monitor billed and unbilled trips so that I can track billing progress. | Given trip records exist, when I view their billing status, then the system identifies billed and unbilled trips. Error: If no records exist, the system displays a message. |
| REQ-06 | As an Office Staff member, I want to view unbilled trips so that I can identify trips that still need billing. | Given unbilled trips exist, when I open the unbilled list, then the system displays them. Error: If no unbilled trips exist, the system displays a message. |
| REQ-07 | As an Operations Manager, I want to search previous records so that I can retrieve trip and billing information easily. | Given records exist, when I search using available details, then the system displays matching records. Error: If no matching record is found, the system displays a message. |
| REQ-08 | As an Office Staff member, I want to record and retrieve transmittal information so that related documents are organized. | Given transmittal details are available, when I save or search for a record, then the system stores or displays the information. Error: If required details are missing, the system displays an error message. |



# 4. NONFUNCTIONAL REQUIREMENTS

| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Performance | The system shall display search results within 3 seconds. |
| NFR-02 | Security | The system shall require users to log in before accessing records. |
| NFR-03 | Usability | A user shall be able to record a trip within 5 minutes after basic instructions. |
| NFR-04 | Accessibility | The system shall allow users to navigate its main functions using a keyboard. |

## 4.1 Project Constraints


# 5. REQUIREMENTS TRACEABILITY MATRIX

| Requirement ID | Requirement Description |
|---|---|
| REQ-01 | Record daily trips. |
| REQ-02 | View trip records. |
| REQ-03 | Update trip records. |
| REQ-04 | Record billing information. |
| REQ-05 | Monitor billed and unbilled trips. |
| REQ-06 | View unbilled trips. |
| REQ-07 | Search previous records. |
| REQ-08 | Record and retrieve transmittal information. |
| NFR-01 | Display search results within 3 seconds. |
| NFR-02 | Require user login. |
| NFR-03 | Allow trip recording within 5 minutes. |
| NFR-04 | Support keyboard navigation. |


# 6. PEER REVIEW CHECKLIST

| Checklist Question | Yes | No |
|---|:---:|:---:|
| Every story has a role, a goal, and a benefit. | ✓ | |
| Every story is small enough for one week. | ✓ | |
| Every criterion can be tested. | ✓ | |
| Every story has an error case. | ✓ | |
| Every quality requirement has a number. | ✓ | |
| Every requirement has a unique ID. | ✓ | |
| Assumptions not from the beneficiary are marked. | | ✓ |

## Partner's Comments

1. The requirements are clear and organized according to the system's functions.
2. The system's scope is appropriate and focuses on trip recording and billing.

| No. | Constraint | Type |
|---|---|---|
| 1 | The system must be developed using Python. | Technical |
| 2 | The system must use available company resources to minimize additional expenses. | Economic |
| 3 | Company and customer information must remain confidential. | Ethical |

