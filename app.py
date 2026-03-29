import streamlit as st

st.set_page_config(page_title="Library App", page_icon="📚", layout="wide")

# ---------- FAKE DATABASE ----------
if "users" not in st.session_state:
    st.session_state.users = {
        "admin": {"password": "1234", "books": []}
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None

# ---------- BOOK DATABASE ----------
BOOKS = ["Python", "Java", "C++", "Data Science", "AI", "Machine Learning"]

# ---------- CSS ----------
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.stButton>button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
.card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

# ---------- AUTH FUNCTIONS ----------
def login(username, password):
    if username in st.session_state.users:
        if st.session_state.users[username]["password"] == password:
            st.session_state.logged_in = True
            st.session_state.current_user = username
            return True
    return False

def signup(username, password):
    if username in st.session_state.users:
        return False
    st.session_state.users[username] = {"password": password, "books": []}
    return True

def logout():
    st.session_state.logged_in = False
    st.session_state.current_user = None

# ---------- LIBRARY FUNCTIONS ----------
def borrow_book(book):
    user = st.session_state.current_user
    if book in st.session_state.users[user]["books"]:
        return "⚠️ Already borrowed!"
    st.session_state.users[user]["books"].append(book)
    return f"✅ {book} borrowed!"

def return_book(book):
    user = st.session_state.current_user
    if book in st.session_state.users[user]["books"]:
        st.session_state.users[user]["books"].remove(book)
        return f"🔁 {book} returned!"
    return "❌ Book not found!"

# ---------- LOGIN / SIGNUP UI ----------
if not st.session_state.logged_in:

    st.title("📚 Library System Login")

    menu = st.radio("Select", ["Login", "Signup"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if menu == "Login":
        if st.button("Login"):
            if login(username, password):
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid credentials")

    elif menu == "Signup":
        if st.button("Create Account"):
            if signup(username, password):
                st.success("Account created! Please login.")
            else:
                st.error("User already exists")

# ---------- MAIN APP ----------
else:
    user = st.session_state.current_user

    # Header
    col1, col2 = st.columns([8, 1])
    with col1:
        st.title(f"📚 Welcome {user}")
    with col2:
        if st.button("Logout"):
            logout()
            st.rerun()

    # Sidebar
    menu = st.sidebar.selectbox(
        "Menu",
        ["Dashboard", "Borrow Book", "Return Book", "My Books"]
    )

    # ---------- DASHBOARD ----------
    if menu == "Dashboard":
        st.subheader("📊 Dashboard")

        total_books = len(BOOKS)
        borrowed = len(st.session_state.users[user]["books"])

        col1, col2 = st.columns(2)
        col1.metric("Total Books", total_books)
        col2.metric("Borrowed Books", borrowed)

    # ---------- BORROW ----------
    elif menu == "Borrow Book":
        st.subheader("📖 Borrow Book")

        book = st.selectbox("Select Book", BOOKS)

        if st.button("Borrow"):
            st.success(borrow_book(book))

    # ---------- RETURN ----------
    elif menu == "Return Book":
        st.subheader("🔁 Return Book")

        user_books = st.session_state.users[user]["books"]

        if user_books:
            book = st.selectbox("Select Book", user_books)
            if st.button("Return"):
                st.success(return_book(book))
        else:
            st.info("No books to return")

    # ---------- MY BOOKS ----------
    elif menu == "My Books":
        st.subheader("📚 My Books")

        books = st.session_state.users[user]["books"]

        if books:
            for b in books:
                st.write("📖", b)
        else:
            st.info("No books borrowed")