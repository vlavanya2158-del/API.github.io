import requests
import json
from tabulate import tabulate

def define_api_interface():
    """
    Demonstrates defining an API Interface.
    """
    print("\n--- Defining API Interface ---")
    api_url = "https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=29fca30da3bb792691009f159ab430f0"
    supported_method = ["GET"]
    print(f"API Endpoint: {api_url}")
    print(f"Supported Methods: {supported_method}")
    
def remote_api_example():
    print("\n--- Remote API Example ---")
    
    url_age = "https://api.agify.locio?name=Lavanya"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agify API Response (Pridict Age):")
        print(tabulate(data.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print(f"Error fetching Agify API:",e)
        
    url_crypto = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-yD5NA49ah5QkCFUQEY8DBRr3"
    try:
        response = requests.get(url_crypto)
        response.raise_for_status()
        crypto_data = response.json()
        print(f"\nCoingecko API Response (Bitcoin price USD):")
        print(tabulate(crypto_data['bitcoin'].items(), headers=["Currency", "Price"]))
    except requests.exceptions.RequestException as e:
        print("Error fetching Coingecko API:",e)  
          
    url_covid = "https://disease.sh/v3/covid-19/all"
    try:
        response = requests.get(url_covid)
        response.raise_for_status()
        covid_data = response.json()
        
        print(f"\nCOVID-19 Global Cases: {covid_data['cases']:,},Deaths: {covid_data['deaths']:,}")
        
    except requests.exceptions.RequestException as e:
        print("Error fetching COVID-19 API:",e) 
        
def api_from_command_line():
    print("\n--- API from Command Line Example ---")
    try:
        post_id = input("Enter a post ID (1-100): ")
        url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
        response = requests.get(url)
        response.raise_for_status()
        post = response.json()
        
        print("\n Post Details:")
        print(tabulate(post.items(), headers=["Field", "Value"]))   
    except requests.exceptions.RequestException as e:
        print("Error fetching post:",e)
    except ValueError:
        print("Invalid input. Please enter a numeric post ID.")
        
def api_limits_example():
    print("\n--- API rate limits Example ---")
    max_requests_per_minute = 5
    current_requests = 3
    
    print(f"Max requests allowed per minute: {max_requests_per_minute}")
    if current_requests < max_requests_per_minute:
        print("You can make more requests")
    else:
        print("Request limit reached. Please wait.")

def api_for_js_spa():
    print("\n--- API in JavaScript SPA ---")
    example_js_code = """
        fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-yD5NA49ah5QkCFUQEY8DBRr3')
        .then(response => response.json())
        .then(data => console.log('Bitcoin Price USD:', data))
        .catch(error => console.error(error)); 
        """
    print("Example JS code to fetch API data in SPA:\n", example_js_code)
    
def api_on_action_js_spa():
    """
    Demonstrate 
    """
    print("\n--- API on Action: JavaScript SPA Demo ---")
    html_content = """
    <!DOCTYPE HTML>
    <html>
    <head>
    <title>SPA API Demo</title>
    </head>
    <body>
        <h2>Bitcoin Price in USD (via API)</h2>
        <div id="price>Loading...</div>
        
        <script>
            fetch('https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&x_cg_demo_api_key=CG-yD5NA49ah5QkCFUQEY8DBRr3')
            .then(response => response.json())
            .then(data => {
                document.getElementById('price').innerText = 'Bitcoin Price USD: ' + data.bitcoin.usd;
            }) 
            .catch(error => {
                document.getElementById('price').innerText = 'Error fetching data';
                console.error(error);
            });
        </script>
    </body>
    </html>    
    """
    
    file_name = "spa_api_demo.html"
    with open(file_name, "w") as f:
        f.write(html_content)
    print(f"SPA demo HTML file created: {file_name}")
    print("Open this file in a browser to see live API data in action.")

if __name__ == "__main__":
    print("\n===== ENHANCED REAL-TIME API INTEGRATION IN PYTHON DEMO =====")
    define_api_interface()
    remote_api_example()
    api_from_command_line()
    api_limits_example()
    api_for_js_spa()
    api_on_action_js_spa()
    print("\n===== DEMO COMPLETED =====")