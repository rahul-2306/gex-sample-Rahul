async function runScanner() {

const body = {

base_url: document.getElementById("base_url").value,

api_key: document.getElementById("api_key").value,

webhook_secret: document.getElementById("webhook_secret").value

};

document.getElementById("results").innerHTML =
"<h3>Running Scan...</h3>";

const response = await fetch("/scanner/run", {

method: "POST",

headers: {

"Content-Type": "application/json"

},

body: JSON.stringify(body)

});

const data = await response.json();

let html = "";

let pass = 0;

let total = 0;

html += `
<table class="table table-bordered">

<thead>

<tr>

<th>Category</th>

<th>Name</th>

<th>Status</th>

<th>Details</th>

</tr>

</thead>

<tbody>
`;

for (const t of data.functional) {

total++;

if (t.status === "PASS") pass++;

html += `
<tr>

<td>Functional</td>

<td>${t.name}</td>

<td>${badge(t.status)}</td>

<td>${t.response_time_ms} ms</td>

</tr>
`;

}

for (const t of data.security) {

total++;

if (t.status === "PASS") pass++;

html += `
<tr>

<td>${t.type}</td>

<td>${escapeHtml(t.payload || "")}</td>

<td>${badge(t.status)}</td>

<td>${t.status_code ?? ""}</td>

</tr>
`;

}

html += "</tbody></table>";

document.getElementById("results").innerHTML = html;

document.getElementById("functionalCount").innerHTML =
data.functional.length;

document.getElementById("securityCount").innerHTML =
data.security.length;

document.getElementById("avgLatency").innerHTML =
data.performance.average_ms + " ms";

document.getElementById("score").innerHTML =
Math.round((pass / total) * 100);

}

function badge(status){

if(status==="PASS")
return '<span class="badge bg-success">PASS</span>';

if(status==="FAIL")
return '<span class="badge bg-danger">FAIL</span>';

return '<span class="badge bg-warning">WARN</span>';

}

function escapeHtml(text){

const div=document.createElement("div");

div.innerText=text;

return div.innerHTML;

}
