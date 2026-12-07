async function sendtxt(text){
  console.log("sendtxt functin is used here");
  console.log(text);
  var div = document.createElement('div');
  div.innerText = text
  div.setAttribute('class', 'message receiver-message'); 
  document.getElementById("willyou").appendChild(div);

}
async function trans() {
  const username = "fucker"
  const x = document.getElementById('t').value
  const url = "http://127.0.0.1:8000/submit/";
    const response = await fetch(url, {
    method: "POST",
    headers:{"Content-type" : "application/json"},
    body: JSON.stringify({ username: username, msg : x}),
    });
    const result = await response.json();
    
    sendtxt(result)
}
