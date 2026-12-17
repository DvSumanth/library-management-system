
const API = "http://127.0.0.1:8000";

// Display selected section
function showPage(pageName) {
    const pages = document.querySelectorAll(".page");

    pages.forEach(page => {
        page.style.display = "none";
    });

    document.getElementById(pageName).style.display = "block";

    if (pageName === "dashboard") loadDashboard();
    if (pageName === "books") loadBooks();
    if (pageName === "members") loadMembers();
}

// Common API request function
async function apiRequest(url, options = {}) {
    const response = await fetch(API + url, options);

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.detail || "Request failed");
    }

    return data;
}

// Display data in a table
function displayTable(containerId, columns, rows) {
    const container = document.getElementById(containerId);
    container.innerHTML = "";

    if (rows.length === 0) {
        container.textContent = "No records found.";
        return;
    }

    const table = document.createElement("table");
    const header = document.createElement("tr");

    columns.forEach(column => {
        const th = document.createElement("th");
        th.textContent = column.label;
        header.appendChild(th);
    });

    table.appendChild(header);

    rows.forEach(row => {
        const tr = document.createElement("tr");

        columns.forEach(column => {
            const td = document.createElement("td");
            td.textContent = row[column.key] ?? "";
            tr.appendChild(td);
        });

        table.appendChild(tr);
    });

    container.appendChild(table);
}

// DASHBOARD
async function loadDashboard() {
    try {
        const books = await apiRequest("/books/");
        const members = await apiRequest("/members/");

        let totalBorrowings = 0;

        for (const member of members) {
            const active = await apiRequest(
                `/borrowings/member/${member.memberId}/active`
            );

            totalBorrowings += active.length;
        }

        document.getElementById("booksCount").textContent = books.length;
        document.getElementById("membersCount").textContent = members.length;
        document.getElementById("borrowingsCount").textContent = totalBorrowings;

    } catch (error) {
        alert("Dashboard error: " + error.message);
    }
}

// BOOKS
async function loadBooks() {
    try {
        const books = await apiRequest("/books/");

        displayTable("bookList", [
            { key: "bookId", label: "Book ID" },
            { key: "title", label: "Title" },
            { key: "author", label: "Author" },
            { key: "isbn", label: "ISBN" },
            { key: "totalCopies", label: "Total Copies" },
            { key: "availableCopies", label: "Available Copies" }
        ], books);

    } catch (error) {
        alert("Book error: " + error.message);
    }
}

document.getElementById("bookForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const book = {
        bookId: Number(document.getElementById("bookId").value),
        title: document.getElementById("bookTitle").value,
        author: document.getElementById("bookAuthor").value,
        isbn: document.getElementById("bookISBN").value,
        totalCopies: Number(document.getElementById("totalCopies").value)
    };

    try {
        await apiRequest("/books/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(book)
        });

        alert("Book added successfully!");
        this.reset();
        loadBooks();
        loadDashboard();

    } catch (error) {
        alert("Book error: " + error.message);
    }
});

// SEARCH BOOKS
async function searchBooks() {
    const searchText = document.getElementById("bookSearch").value;

    try {
        const books = await apiRequest(
            "/books/search?search_text=" + encodeURIComponent(searchText)
        );

        displayTable("bookList", [
            { key: "bookId", label: "Book ID" },
            { key: "title", label: "Title" },
            { key: "author", label: "Author" },
            { key: "isbn", label: "ISBN" },
            { key: "totalCopies", label: "Total Copies" },
            { key: "availableCopies", label: "Available Copies" }
        ], books);

    } catch (error) {
        alert("Search error: " + error.message);
    }
}

// MEMBERS
async function loadMembers() {
    try {
        const members = await apiRequest("/members/");

        displayTable("memberList", [
            { key: "memberId", label: "Member ID" },
            { key: "name", label: "Name" },
            { key: "email", label: "Email" }
        ], members);

    } catch (error) {
        alert("Member error: " + error.message);
    }
}

document.getElementById("memberForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const member = {
        memberId: Number(document.getElementById("memberId").value),
        name: document.getElementById("memberName").value,
        email: document.getElementById("memberEmail").value
    };

    try {
        await apiRequest("/members/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(member)
        });

        alert("Member registered successfully!");
        this.reset();
        loadMembers();
        loadDashboard();

    } catch (error) {
        alert("Member error: " + error.message);
    }
});

// BORROW BOOK
document.getElementById("borrowForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const borrowing = {
        bookId: Number(document.getElementById("borrowBookId").value),
        memberId: Number(document.getElementById("borrowMemberId").value)
    };

    try {
        await apiRequest("/borrowings/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(borrowing)
        });

        alert("Book borrowed successfully!");
        this.reset();
        loadDashboard();

    } catch (error) {
        alert("Borrowing error: " + error.message);
    }
});

// VIEW ACTIVE BORROWINGS
async function loadActiveBorrowings() {
    const memberId = document.getElementById("activeMemberId").value;

    if (!memberId) {
        alert("Please enter Member ID");
        return;
    }

    try {
        const borrowings = await apiRequest(
            `/borrowings/member/${memberId}/active`
        );

        displayTable("activeBorrowingList", [
            { key: "borrowingId", label: "Borrowing ID" },
            { key: "bookId", label: "Book ID" },
            { key: "memberId", label: "Member ID" },
            { key: "borrowDate", label: "Borrow Date" },
            { key: "dueDate", label: "Due Date" }
        ], borrowings);

    } catch (error) {
        alert("Borrowing error: " + error.message);
    }
}

// RETURN BOOK
document.getElementById("returnForm").addEventListener("submit", async function(event) {
    event.preventDefault();

    const borrowingId = document.getElementById("returnBorrowingId").value;

    try {
        const result = await apiRequest(
            `/borrowings/${borrowingId}/return`,
            {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({})
            }
        );

        alert("Book returned successfully! Late fee: ₹" + result.lateFee);

        this.reset();
        loadDashboard();

    } catch (error) {
        alert("Return error: " + error.message);
    }
});

// VIEW BORROWING HISTORY
async function loadBorrowingHistory() {
    const memberId = document.getElementById("historyMemberId").value;

    if (!memberId) {
        alert("Please enter Member ID");
        return;
    }

    try {
        const history = await apiRequest(
            `/borrowings/member/${memberId}/history`
        );

        displayTable("historyList", [
            { key: "borrowingId", label: "Borrowing ID" },
            { key: "bookId", label: "Book ID" },
            { key: "borrowDate", label: "Borrow Date" },
            { key: "dueDate", label: "Due Date" },
            { key: "returnDate", label: "Return Date" },
            { key: "lateFee", label: "Late Fee" },
            { key: "isReturned", label: "Returned" }
        ], history);

    } catch (error) {
        alert("History error: " + error.message);
    }
}

// Load dashboard when page opens
loadDashboard();
