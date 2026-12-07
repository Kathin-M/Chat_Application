async function trans() {
  
  const x = document.getElementById('t').value
  const url = "http://127.0.0.1:8000/submit/" + x;
  try {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Response status: ${response.status}`);
    }

    const result = await response.json();
    console.log(result);
  } catch (error) {
    console.error(error.message);
  }
}