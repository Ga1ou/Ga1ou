![Shaun Sun](assets/husky-nordic.svg)

Hi, I'm Shaun from Taiwan, and I like stinky tofu. I build small tools in Python that take repetitive work off people's hands.

## Live Demo

Tap a link to open it on your phone. Nothing to install.

- **[Salt Bay](https://ga1ou.github.io/gta/)**<br>
  A 3D open-world driving game. Borrow a car, run deliveries, drift, and shake off the police. Works on phones and computers.
- **[Stock Evaluation](https://ga1ou.github.io/evaluation_stock/)**<br>
  Type any name to get in. Pick a company to see its valuation and news. There is also a mini game, and you can add the app to your home screen.
- **[A question](https://ga1ou.github.io/clickme/)**<br>
  A date invitation where the No button dodges you.
- **[Sales Dashboard](https://ga1ou.github.io/sales_dashboard/)**<br>
  Load an xlsx file of shipments to chart revenue trends and rank customers and products. The data is processed only in your browser and never sent anywhere.
- **[Book a restaurant](https://ga1ou.github.io/book_restaurant/)**<br>
  Pick a restaurant, party size, date and time to get a cheat sheet and a button that opens the booking page. For restaurants that only take phone bookings, you can call straight from the page.
- **[Taiwan Railway tickets](https://ga1ou.github.io/get_train_ticket/)**<br>
  Pick the stations, weekday and time slot. It works out the latest date you can book now, then gives you a cheat sheet and a button that opens the Taiwan Railway booking page.
- **[High Speed Rail tickets](https://ga1ou.github.io/hsr_ticket/)**<br>
  Pick the stations, date, time and number of tickets to get a cheat sheet and a button that opens the High Speed Rail booking page.

### iPhone app

- **[booking_toolbox](https://github.com/Ga1ou/-booking_toolbox)**<br>
  One iPhone app, named 訂票訂位, that holds the three booking helpers above: one icon, three tools. It is not on the App Store. You install it on your own iPhone with Xcode on a Mac.

### Desktop tools

These three run on a Windows PC. On a phone, the links show what they do, with screenshots.

- **[get_train_ticket](https://github.com/Ga1ou/get_train_ticket)**<br>
  Pick the stations, weekday and time. It finds the newest trains on sale and opens the booking form. The phone version is under Live Demo above.
- **[hsr_ticket](https://github.com/Ga1ou/hsr_ticket)**<br>
  Pick a train and it opens the booking page, with a cheat sheet that copies your details in one click. The phone version is under Live Demo above.
- **[book_restaurant](https://github.com/Ga1ou/book_restaurant)**<br>
  Pick a restaurant, party size, date and time and it opens the booking page, with a one-click copy cheat sheet. For phone-only restaurants, it gives you the number and what to say. The phone version is under Live Demo above.

## Dashboard

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/dashboard-dark.svg">
  <img src="assets/dashboard.svg" alt="Project dashboard in Chinese: how complete each project is, what the projects are built with, and the share of to-do items done">
</picture>

<details>
<summary><b>To-do</b> (click to see the list for each project)</summary>
<br>

<!-- todo:start -->
| Project | Done | Progress |
| --- | :-: | :-: |
| [get_train_ticket](https://github.com/Ga1ou/get_train_ticket) | 8 / 11 | 73% |
| [hsr_ticket](https://github.com/Ga1ou/hsr_ticket) | 6 / 9 | 67% |
| [book_restaurant](https://github.com/Ga1ou/book_restaurant) | 5 / 8 | 62% |
| [booking_toolbox](https://github.com/Ga1ou/-booking_toolbox) | 2 / 4 | 50% |
| [slaude_pic](https://github.com/Ga1ou/slaude_pic) | 2 / 3 | 67% |
| [Account and security](https://github.com/Ga1ou) | 3 / 4 | 75% |
| [selenium_sports](https://github.com/Ga1ou/selenium_sports) | 3 / 5 | 60% |

**get_train_ticket**

- [x] Fill in the Taiwan Railway search and booking forms automatically
- [x] Pick the station, weekday and time in a window
- [x] Enter the ID number in the window
- [x] Build and publish the exe automatically when a tag is pushed
- [x] Automated tests
- [x] User guide on the wiki
- [ ] Book a real ticket with the new window to confirm it works
- [x] Add Chu-Kuang, Puyuma and other train types to the menu
- [ ] Search the five new train types on the real Taiwan Railway site
- [x] Phone page that works from a link
- [ ] Book a ticket on a real phone by following the cheat sheet

**hsr_ticket**

- [x] Pick the train and enter the passenger in a window
- [x] Booking cheat sheet with one-click copy
- [x] Build and publish the exe automatically when a tag is pushed
- [x] Automated tests
- [x] Go through a real booking with the cheat sheet
- [x] Phone page that works from a link
- [ ] Book a ticket on a real phone by following the cheat sheet
- [ ] Support return tickets and other ticket types
- [ ] Choose between this and hsr_scheduler, and keep only one

**book_restaurant**

- [x] Pick the restaurant, party size, date and time in a window
- [x] Booking cheat sheet with one-click copy and a back button
- [x] Build and publish the exe automatically when a tag is pushed
- [x] Automated tests
- [x] Phone page that works from a link
- [ ] Try calling, LINE and adding to the home screen on a real phone
- [ ] Open all 38 restaurant booking links to check them
- [ ] Book a real table by following the cheat sheet

**booking_toolbox**

- [x] iPhone app whose home screen lists the three tools
- [x] Build on a cloud Mac and test on an iPhone simulator automatically
- [ ] Install it on a real iPhone with Xcode on a Mac
- [ ] Try copying, calling and opening the booking pages on a real iPhone

**slaude_pic**

- [x] 14 illustrations in different styles
- [x] Showcase page
- [ ] Pick the favourite styles

**Account and security**

- [x] Turn on two-factor authentication on GitHub
- [x] Turn on security scanning and branch protection for the public booking tools
- [x] Remove phone numbers from old history
- [ ] Turn on security scanning for the other public repos

**selenium_sports**

- [x] Open the badminton court booking page automatically at the set time
- [x] Scheduling script with a chosen weekday and time
- [x] Automated tests
- [ ] Install the schedule on the home computer
- [ ] Confirm what time court booking actually opens
<!-- todo:end -->

</details>

## Projects

| Project | What it does | Tech |
| --- | --- | --- |
| [get_train_ticket](https://github.com/Ga1ou/get_train_ticket) | Finds the newest trains on sale for a chosen route on the Taiwan Railway site and opens the booking form. Has a desktop window, a packaged exe and a phone page | Python, Selenium, Tkinter, HTML, JavaScript, GitHub Actions |
| [hsr_ticket](https://github.com/Ga1ou/hsr_ticket) | High Speed Rail booking helper: pick a train and it opens the booking page, with a one-click copy cheat sheet. Has a packaged exe and a phone page | Python, Tkinter, HTML, JavaScript, GitHub Actions |
| [book_restaurant](https://github.com/Ga1ou/book_restaurant) | Restaurant booking helper covering 38 restaurants: pick the restaurant, party size and date and it opens the booking page with a cheat sheet. You press the final submit yourself. Has a packaged exe and a phone page | Python, Tkinter, HTML, JavaScript, GitHub Actions |
| [booking_toolbox](https://github.com/Ga1ou/-booking_toolbox) | iPhone app that puts the restaurant, Taiwan Railway and High Speed Rail helpers behind one icon. The pages are stored inside the app, so the tools open without a connection. Installed with Xcode | Swift, SwiftUI, WebKit, GitHub Actions |
| [patagonia](https://github.com/Ga1ou/patagonia) | Desktop app that collects quarterly reports of Taiwanese companies and manages EPS estimates | Python, SQLite |
| [evaluation_stock](https://github.com/Ga1ou/evaluation_stock) | Stock valuation web app that can be installed on a phone | HTML, JavaScript, PWA |
| [Data-Engineering-Project](https://github.com/Ga1ou/Data-Engineering-Project) | ETL pipeline that collects the market value of the world's ten largest banks, converts currencies and stores the results in a database | Python |
| [Data-mining-project](https://github.com/Ga1ou/Data-mining-project) | Predicts video views and likes from YouTube statistics | Jupyter Notebook |

## Contact

[LinkedIn](https://www.linkedin.com/in/shang-yi-sun-5aab1621a/)
