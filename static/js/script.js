async function addSale() {

    const customer_name = document.getElementById("customer_name").value;
    const product = document.getElementById("product").value;
    const quantity = document.getElementById("quantity").value;
    const price = document.getElementById("price").value;

    // Validation
    if (
        customer_name.trim() === "" ||
        product.trim() === "" ||
        quantity.trim() === "" ||
        price.trim() === ""
    ) {
        alert("Please fill all fields");
        return;
    }

    try {

        const response = await fetch('/add_sale', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                customer_name,
                product,
                quantity,
                price
            })
        });

        const data = await response.json();

        alert(data.message);

        // Clear inputs
        document.getElementById("customer_name").value = "";
        document.getElementById("product").value = "";
        document.getElementById("quantity").value = "";
        document.getElementById("price").value = "";

        loadSales();

    } catch (error) {
        console.error(error);
        alert("Error adding sale");
    }
}

async function loadSales() {

    try {

        const response = await fetch('/get_sales');

        const data = await response.json();

        const salesTable = document.getElementById("salesTable");

        salesTable.innerHTML = "";

        data.sales.reverse().forEach(sale => {

            salesTable.innerHTML += `
                <tr>
                    <td>${sale.Date}</td>
                    <td>${sale["Customer Name"]}</td>
                    <td>${sale.Product}</td>
                    <td>${sale.Quantity}</td>
                    <td>₹${sale.Price}</td>
                    <td>₹${sale.Total}</td>
                </tr>
            `;
        });

        document.getElementById("grandTotal").innerText =
            `₹${Number(data.grand_total).toFixed(2)}`;

    } catch (error) {
        console.error(error);
    }
}

loadSales();