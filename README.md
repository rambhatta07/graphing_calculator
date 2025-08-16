# Graphing Calculator (Python + Tkinter)

A desktop application built in Python that combines a **graphing calculator** with a **login and account management system**.  
Features include plotting multiple mathematical functions, conic sections, tangent/normal line calculations, and interactive zoom/range controls.  

---

## Features
- **Login & Registration** with MySQL database and email verification  
- **Multi-equation plotting** (linear, quadratic, trigonometric, etc.)  
- **Conic Sections** – parabola, ellipse, hyperbola, circle  
- **Tangent & Normal lines** at user-selected points (calculated via Sympy)  
- **Interactive graph controls** – zoom, pan, reset range  

---

## Software Specifications
- Tested on **Windows**. Compatible with **PC, Laptop, and Mac**.  
- Requires **Python 3.9+** for optimum functioning.  
- **Tkinter 8.5+** for GUI.  
- **MySQL (any version)** as the RDBMS for user login data.  
- Database:  
  - `user` database on `localhost`  
  - Table: `users_list` (stores Name, Username, Password, Date, Email)  
- Python MySQL connector manages DB integration.  

---

## Modules Used
- **NumPy** → generate points for graph plotting, non-algebraic functions.  
- **SymPy** → symbolic computation, algebra, calculus, tangent/normal derivation.  
- **Matplotlib** → embedding plots inside Tkinter GUI.  
- **Tkinter** → GUI framework.  
- **email** → generate confirmation emails.  
- **smtplib** → send emails over SMTP.  
- **tkscrolledframe** → adds scrollable frames in GUI.  
- **re** → regex for email validation.  

---

## User Defined Functions

### `login_page.py`
- **login_page()** → Displays login form (username + password).  
- **create_account()** → Opens account creation form (name, email, username, password).  
- **submit_acc_det()** → Validates inputs and inserts into MySQL table.  
- **submit()** → Verifies login credentials, handles DB errors, redirects to main page.  
- **mail()** → Sends registration confirmation email using SMTP.  

### `main_page.py`
- **main_page()** → Main GUI, includes graph display, input panel, and controls.  
- **add1(conicname=0)** → Adds new equation or conic entry to scroll menu.  
- **sys_exit()** → Closes the app safely.  
- **plot_graph()** → Plots user-entered equations on the graph.  
- **conic1()** → Displays conic section options.  
- **parabola(), hyperbola(), circle(), ellipse(), posl()** → Submenus for conic equations.  
- **conic_conic()** → Looping function handling conic logic.  
- **conic_tangnor() & tangnor()** → Compute tangent and normal equations for conics & general curves.  

---

## Data Structures
- Conic section equations stored in **dictionary structures**.  
- Other details (e.g., user DB entries) stored as **strings**.  

---