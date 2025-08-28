from flask import Blueprint
from  ..controllers.transaction_controller import create_checkout_session , fetch_transactions , stripe_webhook
# Define the blueprint for transaction-related routes
transaction_bp = Blueprint('transaction_bp', __name__, url_prefix='/api/transactions')

# Example route: Get all transactions
@transaction_bp.route('/', methods=['GET'])
def get_all_transactions():
    # Logic to fetch and return all transactions
    return fetch_transactions()

# Example route: Stripe webhook to handle payment events
@transaction_bp.route('/stripe-webhook', methods=['POST'])
def stripe_webhook():
    # Logic to handle Stripe webhook events
    return stripe_webhook()

# Example route: Pay fee for a patient
@transaction_bp.route('/pay-fee', methods=['POST'])
def pay_fee():
    # Logic to process the payment for a fee
    return create_checkout_session()
