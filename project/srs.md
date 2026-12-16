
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
