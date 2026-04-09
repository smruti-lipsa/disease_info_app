import requests
from flask import Flask, render_template, request

app = Flask(__name__)

def get_ncbi_data(query):
    try:
       
        search_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=medgen&term={query}&retmode=json"
        search_response = requests.get(search_url).json()
        id_list = search_response.get('esearchresult', {}).get('idlist', [])
        
        if not id_list:
            return None

       
        id_to_fetch = id_list[0]
        summary_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=medgen&id={id_to_fetch}&retmode=json"
        summary_response = requests.get(summary_url).json()
        
        result_data = summary_response.get('result', {}).get(id_to_fetch, {})

        name = result_data.get('title') or "Unknown Disease"
        description = result_data.get('definition') or result_data.get('description')
        
        if not description or description == "None":
            description = "No detailed summary available in the NCBI MedGen database for this specific ID."

        return {
            "name": name,
            "description": description,
            "source": f"NCBI MedGen (ID: {id_to_fetch})"
        }
    except Exception as e:
        print(f"Error encountered: {e}")
        return None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('disease_name')
    disease = get_ncbi_data(query)
    return render_template('result.html', disease=disease, query=query)

if __name__ == '__main__':
    app.run(debug=True)