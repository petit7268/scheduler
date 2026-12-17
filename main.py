import sys
from pathlib import Path

# Add the pricedropcheck project to the path
sys.path.insert(0, str(Path(__file__).parent.parent / "pricedropcheck" / "src"))
# Add the les_portageurs_web_scrapping project to the path
# (inserted last so its src dir wins for shared names like send_email.py)
sys.path.insert(0, str(Path(__file__).parent.parent / "les_portageurs_web_scrapping" / "src"))
# sys.path.insert(0, str(Path(__file__).parent.parent / "tuya-ir" / "src"))

from apscheduler.schedulers.blocking import BlockingScheduler

import price_drop_checker
import portageurs
# from classes.heat_pump import HeatPump


run_price_dropcheck = price_drop_checker.price_drop_checker
scrape_lesportageurs = portageurs.scrape_lesportageurs
# Create the instance ONCE so change-detection persists across jobs
# heat_pump = HeatPump.from_files()
scheduler = BlockingScheduler()

# PriceDropCheck : toutes les 8 heures
run_price_dropcheck()
scheduler.add_job(
    run_price_dropcheck,
    "interval",
    hours=4,
    max_instances=1
)

# Les Portageurs : toutes les 45 minutes
scrape_lesportageurs()
scheduler.add_job(
    scrape_lesportageurs,
    "interval",
    minutes=60*2,
    max_instances=1
)

# Heat pump : toutes les 15 minutes
# control_heat_pump(heat_pump)  # optional initial run, same as your pattern
# scheduler.add_job(
#     lambda: control_heat_pump(heat_pump),
#     "interval",
#     minutes=15,
#     max_instances=1,
# )
scheduler.start()