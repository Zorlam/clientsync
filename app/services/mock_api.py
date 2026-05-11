import random
from datetime import datetime, timedelta

MOCK_CUSTOMERS = [
    {"external_id": "EXT-001", "name": "Alice Johnson", "email": "alice@example.com", "phone": "555-1001", "status": "active"},
    {"external_id": "EXT-002", "name": "Bob Martinez", "email": "bob@example.com", "phone": "555-1002", "status": "active"},
    {"external_id": "EXT-003", "name": "Carol White", "email": "carol@example.com", "phone": "555-1003", "status": "inactive"},
    {"external_id": "EXT-004", "name": "David Kim", "email": "david@example.com", "phone": "555-1004", "status": "active"},
    {"external_id": "EXT-005", "name": "Eva Brown", "email": "eva@example.com", "phone": "555-1005", "status": "active"},
    {"external_id": "EXT-006", "name": "Frank Lee", "email": "frank@example.com", "phone": "555-1006", "status": "pending"},
    {"external_id": "EXT-007", "name": "Grace Chen", "email": "grace@example.com", "phone": "555-1007", "status": "active"},
    {"external_id": "EXT-008", "name": "Henry Davis", "email": "henry@example.com", "phone": "555-1008", "status": "inactive"},
    {"external_id": "EXT-009", "name": "Isla Moore", "email": "isla@example.com", "phone": "555-1009", "status": "active"},
    {"external_id": "EXT-010", "name": "James Wilson", "email": "james@example.com", "phone": "555-1010", "status": "active"},
    {"external_id": "EXT-011", "name": "Karen Taylor", "email": "karen@example.com", "phone": "555-1011", "status": "pending"},
    {"external_id": "EXT-012", "name": "Leo Anderson", "email": "leo@example.com", "phone": "555-1012", "status": "active"},
    {"external_id": "EXT-013", "name": "Mia Thomas", "email": "mia@example.com", "phone": "555-1013", "status": "active"},
    {"external_id": "EXT-014", "name": "Noah Jackson", "email": "noah@example.com", "phone": "555-1014", "status": "inactive"},
    {"external_id": "EXT-015", "name": "Olivia Harris", "email": "olivia@example.com", "phone": "555-1015", "status": "active"},
    {"external_id": "EXT-016", "name": "Paul Martin", "email": "paul@example.com", "phone": "555-1016", "status": "active"},
    {"external_id": "EXT-017", "name": "Quinn Garcia", "email": "quinn@example.com", "phone": "555-1017", "status": "pending"},
    {"external_id": "EXT-018", "name": "Rachel Clark", "email": "rachel@example.com", "phone": "555-1018", "status": "active"},
    {"external_id": "EXT-019", "name": "Sam Lewis", "email": "sam@example.com", "phone": "555-1019", "status": "active"},
    {"external_id": "EXT-020", "name": "Tina Robinson", "email": "tina@example.com", "phone": "555-1020", "status": "inactive"},
]

def fetch_customers():
    """
    Simulates a call to an external API.
    Returns a list of customer dicts with randomized last_order_date.
    """
    results = []
    for customer in MOCK_CUSTOMERS:
        days_ago = random.randint(1, 365)
        order_date = (datetime.utcnow() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
        results.append({**customer, "last_order_date": order_date})
    return results