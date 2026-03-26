import streamlit as st

# Import or paste your BankApplication class here

class BankApplication:
    bank_name = 'SBI'

    def __init__(self, name, account_no, age, mobile_no, balance):
        self.name = name
        self.account_no = account_no
        self.age = age
        self.mobile_no = mobile_no
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Transaction successful. Collected {amount}. Balance: {self.balance}"
        else:
            return "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Deposit successful. Balance: {self.balance}"

    def update_mob_no(self, new_num):
        self.mobile_no = new_num
        return f"Mobile number updated: {self.mobile_no}"

    def check_balance(self):
        return f"Total Account Balance: {self.balance}"


# ---------------- Streamlit UI ---------------- #

st.title("🏦 Bank Application (SBI)")

# Session state to store user
if "user" not in st.session_state:
    st.session_state.user = None

# Create Account
st.sidebar.header("Create Account")

name = st.sidebar.text_input("Name")
account_no = st.sidebar.text_input("Account Number")
age = st.sidebar.number_input("Age", min_value=1)
mobile_no = st.sidebar.text_input("Mobile Number")
balance = st.sidebar.number_input("Initial Balance", min_value=0)

if st.sidebar.button("Create Account"):
    st.session_state.user = BankApplication(name, account_no, age, mobile_no, balance)
    st.success("Account Created Successfully!")

# If user exists
if st.session_state.user:

    st.subheader(f"Welcome, {st.session_state.user.name}")

    option = st.selectbox(
        "Select Operation",
        ["Check Balance", "Deposit", "Withdraw", "Update Mobile Number"]
    )

    # Check Balance
    if option == "Check Balance":
        if st.button("Check"):
            st.info(st.session_state.user.check_balance())

    # Deposit
    elif option == "Deposit":
        amount = st.number_input("Enter amount to deposit", min_value=0)
        if st.button("Deposit"):
            st.success(st.session_state.user.deposit(amount))

    # Withdraw
    elif option == "Withdraw":
        amount = st.number_input("Enter amount to withdraw", min_value=0)
        if st.button("Withdraw"):
            st.warning(st.session_state.user.withdraw(amount))

    # Update Mobile Number
    elif option == "Update Mobile Number":
        new_num = st.text_input("Enter new mobile number")
        if st.button("Update"):
            st.success(st.session_state.user.update_mob_no(new_num))

else:
    st.warning("Please create an account from sidebar 👈")