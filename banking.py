import streamlit as st

st.title("Bank Withdrawal System")

if "balance" not in st.session_state:
    st.session_state.balance = 10000

st.write("Welcome to Banking System")

st.write("Current Balance:", st.session_state.balance)


amount = st.text_input("Enter Withdrawal Amount")

if st.button("Withdraw"):

    try:
        amount = float(amount)

        # Check negative or zero amount
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        # Check insufficient balance
        if amount > st.session_state.balance:
            raise Exception("Insufficient Balance")

        # Withdraw money
        st.session_state.balance = st.session_state.balance - amount

        st.success("Withdrawal Successful")

        st.write("Remaining Balance:", st.session_state.balance)

    except ValueError:
        st.error("Invalid Input! Enter a valid positive amount.")

    except Exception as e:
        st.error(e)