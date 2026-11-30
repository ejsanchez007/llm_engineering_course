import os
import json
from dotenv import load_dotenv
# functions to format the output
from IPython.display import Markdown, display, update_display
# scrapper custom library
from scraper import fetch_website_links, fetch_website_contents
# open AI client
from openai import OpenAI

# Load config
load_dotenv(override = True)

#Constants
AI_MODEL = "gpt-6-luna"
API_KEY = os.getenv('OPENAI_API_KEY')

"""
Builds the prompt to filter the relevant links inside
a site page. Links are extracted using the scraper 
functions
"""
def get_links_user_prompt(url):
    links = fetch_website_links(url)
    
    user_prompt = f"""
Here is the list of links on the website {url}. Decide which 
are relevant web links for a brochure about the company, 
including social networks. Do not include Terms of Service, 
Privacy, email links.
##Links (some might be relative links):
{"\n".join(links)}
""" 
    #print(user_prompt)
    return user_prompt

"""
Creates a and send the request to openAI to filter
the relevant links
"""
def select_relevant_links(url):
    print(f"Selecting relevant links for {url} by calling {AI_MODEL}")

    """
    One Shot Prompting: 
    provide a single example of the expected outputs
    """
    link_system_prompt = """
You are provided with a list of links found on a webpage.
You are able to decide which of the links would be most relevant to include in a brochure about the company,
such as links to an About page, or a Company page, or Careers/Jobs pages.
You must respond in JSON as in this example:
{
    "links": [
        {"type": "about page", "url": "https://full.url/goes/here/about"},
        {"type": "careers page", "url": "https://another.full.url/careers"}
    ]
}
"""

    messages = [
        {"role": "system", "content": link_system_prompt},
        {"role": "user", "content": get_links_user_prompt(url)},
    ]

    response = openai_client.chat.completions.create(
        model = AI_MODEL,
        reasoning_effort = "none",
        messages = messages,
        response_format = {"type": "json_object"}
    )

    result = response.choices[0].message.content
    #print(result)
    # Parse the JSON
    links = json.loads(result)
    print(f"Found {len(links['links'])} relevant links")

    return links

"""
Fetch and format the related content for a given link
"""
def fetch_link_contents(link_data):
    contents = fetch_website_contents(link_data["url"])

    return f"""### Link: {link_data["type"]}\n\n{contents}"""

"""
Get page contents, extract the relevant links and get its
contents also
"""
def fetch_page_and_all_relevant_links(url):
    # get the main page contents
    contents = fetch_website_contents(url)
    # get the main page relevant links
    links = select_relevant_links(url)
    # Use list conprehension to create the contents
    links_contents = "\n\n".join([
        fetch_link_contents(link) for link in links["links"]
    ])

    #Build the full output
    result = f"""## Landing page:

{contents}

## Relevant links

{links_contents}
"""

    return result

"""
Builds a prompt to create the brochure
"""
def get_brochure_user_prompt(company_name, url):
    contents =  fetch_page_and_all_relevant_links(url)

    prompt = f"""You are looking at a company called: {company_name}
Here are the contents of its landing page and other relevant pages;
use this information to build a short brochure of the company. Include
a social networks section if the information is available.

{contents}
"""

    return prompt[:10000]

"""
Request openAI API to create the brochure and stores it in 
"company_brochure.md" file
"""
def create_brochure(company_name, url):
    system_prompt = """You are an assistant that analyzes the contents 
of several relevant pages from a company website and creates a short 
brochure about the company for prospective customers, investors and 
recruits.
**ALWAYS responds in markdown without code blocks**.
Include details of company culture, customers and careers/jobs if you have the information.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": get_brochure_user_prompt(company_name, url)}
    ]

    response = openai_client.chat.completions.create(
        model = AI_MODEL,
        reasoning_effort = "none",
        messages = messages    
    )

    result = response.choices[0].message.content

    filename = f"{company_name.replace(" ", "")}.md"
    file = open(filename, "wt")
    file.write(result)
    file.close()

# Initialize the client
openai_client = OpenAI()


# print(json.dumps(
#     select_relevant_links("https://huggingface.co"),
#     indent = 2
# ))

#print(fetch_page_and_all_relevant_links("https://huggingface.co"))
#create_brochure("Hugging Face", "https://huggingface.co")
create_brochure("Edd Donner", "https://edwarddonner.com")