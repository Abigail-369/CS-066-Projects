from dash import Dash, html, dcc
from dash.dependencies import Input, Output
import dash.dependencies as dd
import plotly.graph_objects as go
import requests

# Website Carbon API: https://api.websitecarbon.com/

def get_website_data(website_url):
    """
    description: gets the data from the Website Carbon API for a given website and puts it into a json file
    params: website_url - the website that the api gets data about
    return: a json file of the api data for a given website
    """
    url = f"https://api.websitecarbon.com/site?url={website_url}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None

def get_carbon_data(website_url):
    """
    description: naviates through dict website_data to get the amount of carbon the website uses from the grid and from renewable energy
    params: website_url - the website that the data is about (passed to get_website_data)
    return: returns a list with 2 elements: the carbon emissions from the grid and from renewable energy sources
    """
    website_data = get_website_data(website_url)

    if website_data: 
        carbon_data = []
        carbon_data.append(website_data['statistics']['co2']['grid']['grams'])
        carbon_data.append(website_data['statistics']['co2']['renewable']['grams'])

    else: 
        return None
    
    return carbon_data

def get_energy_data(website_url): 
    """
    description: navigates through dict website_data to get the amount of energy the website uses each time it's loaded
    params: website_url - the website that the data is about (passed to get_website_data)
    return: returns a float of the amount of energy used to load the gicen website
    """
    website_data = get_website_data(website_url)

    if website_data:
        energy_data = website_data['statistics']['energy']
    
    else: 
        return None
    
    return energy_data

def get_is_green(website_url):
    """
    description: navigates through dict website_data to get whether or not the website is run on a green(environmentally-friendly) server
    params: website_url - the website that the data is about (passed to get_website_data)
    return: returns a boolean(True if green or False is not green) or a string "Unknown" if there isn't enough information about the website's hosting
    """
    website_data = get_website_data(website_url)

    if website_data:
        is_green = website_data['green']

    else:
        return None
    
    return is_green



app = Dash(__name__)


app.layout = html.Div(children = [
    dcc.Markdown(
        id = "title",
        children = "## Carbon Emissions and Energy Usage of Websites"
    ),

    dcc.Markdown(
        id = "website_prompt",
        children = "### Enter a website url to see its environmental impact: "
    ),

    dcc.Input(
        id = "website_input",
        value = "",  
    ),

    dcc.Markdown(
        id = "output_message",
        children = "", 
    ),

    html.Div(children=[
        dcc.Graph(id="carbon_pie_chart", figure = "") 
    ])
])

@app.callback(
    Output("output_message", "children"),
    Input("website_input", "value"),
)
def display_energy_data(website_url):
    """
    description: gets the energy that the website takes to load and formats it into a f-string to be displayed on the dashboard
    params: website_url - the website that the data is about (passed to get_energy_data)
    return: fig: a string w/ info on the energy usage of the website
    """
    energy_data = get_energy_data(website_url)

    if energy_data:
        display_str = f"{website_url} transfers {energy_data:.4f} KWg of energy every time the page is loaded.\n\n"
        return display_str
    
    else:
        return f"{website_url} not found"
    
@app.callback(
    Output("carbon_pie_chart", "figure"),
    Input("website_input", "value"),
)
def update_chart(website_url):
    """
    description: creates a pie chart comparing the percentage of renewable energy and grid energy used by the website, also uses diff colors based on whether or not the website hosting is green
    params: website_url - the website that the data is about (passed to get_carbon_data)
    return: fig: a pie chart depicting info about the carbon emissions and energy use of loading the website
    note: currently the chart doesn't actually show up on the dashboard w/out calling fig.show(), which prevents the other info from showing on the dashboard
    """
    carbon_data = get_carbon_data(website_url)
    isGreen = get_is_green(website_url)

    if carbon_data:
        labels = ['Grid Energy','Renewable Energy']
        values = carbon_data

        if isGreen == True: 
            colors = ['LightGreen', 'SeaGreen']

        elif isGreen == False: 
            colors = ['Crimson', 'LightSalmon']

        else: 
            colors = ['LightSeaGreen', 'MediumSlateBlue']

        fig = go.Figure(data=[go.Pie(labels=labels, values=values)])
        fig.update_traces(marker=dict(colors=colors))
        fig.update_layout(title_text="Carbon Emissions by Energy Source")
       
        return fig.show()
    
    return None


if __name__ == '__main__':
    app.run_server(debug=True)


    

