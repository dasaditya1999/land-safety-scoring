from bs4 import BeautifulSoup

def parse_bhulekh_html(html_content):
    soup = BeautifulSoup(html_content, "lxml")

    data = {}

    # Example extraction (structure may vary)
    try:
        data['owner'] = soup.find(text="Tenant Name").find_next().text.strip()
    except:
        data['owner'] = None

    try:
        data['plot_no'] = soup.find(text="Plot Number").find_next().text.strip()
    except:
        data['plot_no'] = None

    try:
        data['kisam'] = soup.find(text="Kisam").find_next().text.strip()
    except:
        data['kisam'] = None

    return data


def risk_engine(data):
    score = 0
    flags = []

    # Rule 1: Land type
    if data['kisam'] and data['kisam'].lower() != "gharabari":
        score += 50
        flags.append("Non-residential land")

    # Rule 2: Missing owner
    if not data['owner']:
        score += 30
        flags.append("Owner unclear")

    # Rule 3: Missing plot
    if not data['plot_no']:
        score += 20
        flags.append("Plot info missing")

    if score >= 70:
        risk = "HIGH"
    elif score >= 40:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return {
        "score": score,
        "risk": risk,
        "flags": flags
    }


# Example usage
if __name__ == "__main__":
    with open("sample_bhulekh.html", "r", encoding="utf-8") as f:
        html = f.read()

    parsed = parse_bhulekh_html(html)
    result = risk_engine(parsed)

    print(parsed)
    print(result)