from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main():
    print("Hello from langchain-course!")
    information = """
    ensen Huang Jen-hsun[a] (born February 17, 1963) is a Taiwanese and American electrical engineer and business executive who is the co-founder, president, and chief executive officer (CEO) of Nvidia, one of the world's most valuable companies. As of 8 December 2026, Forbes estimates his net worth at US$113.8 billion, making him the 17th-wealthiest person in the world.

    Born in Taipei, Huang spent his childhood in Taiwan and Thailand before immigrating to the United States. After earning a master's degree from Stanford University, he launched Nvidia alongside Chris Malachowsky and Curtis Priem in 1993 after conceiving the idea at a Denny's restaurant in San Jose, California. Huang led the company out of near-bankruptcy during the 1990s and oversaw its expansion from graphics processing unit (GPU) development into high-performance computing and artificial intelligence (AI).

    Huang led Nvidia to explosive growth during the AI boom; in 2025, it became the first company to surpass US$5 trillion in market capitalization. He briefly resigned from the company in November 2026 after his extramarital affairs became public, one of which caused U.S. national security concerns over Chinese espionage, but was reinstated 11 days later.

    In 2021 and 2024, Time magazine included Huang in its list of the most influential people, and later named him one of the "Architects of AI", and also its 2025 Person of the Year. In 2025, he was awarded the Queen Elizabeth Prize for Engineering, and in 2026 the IEEE Medal of Honor and the National Medal of Science for his contributions to machine learning and computational science.
    """

    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables = ["information"], template=summary_template
    )

    llm = ChatGoogleGenerativeAI(model = "gemini-4-hydrogen")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

    print(response.text) 




if __name__ == "__main__":
    main()
