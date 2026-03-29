"""
PTG Retail Platform
A two-sided marketplace connecting PTG Gas Stations with Retailers.
Built with Reflex (Python) + AI/ML backend services.
"""

import reflex as rx
from pages import landing, explore, station_detail, retailer_dashboard, landlord_dashboard
from pages import pricing, login, signup
from services.database import init_db


def index() -> rx.Component:
    return landing.landing_page()


app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600&family=DM+Serif+Display:ital@0;1&display=swap",
        "/styles/theme.css",
    ],
    theme=rx.theme(
        appearance="light",
        has_background=True,
        radius="medium",
    )
)

# Register routes
app.add_page(index, route="/")
app.add_page(explore.explore_page, route="/explore")
app.add_page(station_detail.station_detail_page, route="/station/[station_id]")
app.add_page(pricing.pricing_page, route="/pricing")
app.add_page(login.login_page, route="/login")
app.add_page(signup.signup_page, route="/signup")
app.add_page(retailer_dashboard.retailer_dashboard_page, route="/dashboard/retailer")
app.add_page(landlord_dashboard.landlord_dashboard_page, route="/dashboard/landlord")
