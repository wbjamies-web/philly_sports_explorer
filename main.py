"""
Philly Sports History Explorer
Bruce Jamieson - CS1 Final Project

This website lets someone explore Philadelphia sports history in one place.
The user picks a team, a decade, and a few other filters, and the site shows
the important events that match. The user can also save their favorite
moments and add their own events to the timeline.

Week 14 update: after user testing, I added more events, longer
descriptions, a "Key people" part for every event, team colors, a
background color, and directions on the home page.
"""

from drafter import *
from bakery import assert_equal
from dataclasses import dataclass


set_site_information(
    author="wbjamies@udel.edu (Bruce Jamieson)",
    description="""Philly Sports History Explorer lets fans explore the
    history of the Phillies, Eagles, 76ers, and Flyers in one place.
    You can filter events by team, decade, and championships, save your
    favorite moments, and add your own events to the timeline.""",
    sources=[
        "Official Drafter documentation: "
        "https://drafter-edu.github.io/drafter/",
        "Drafter styling page (for the colors and background): "
        "https://drafter-edu.github.io/drafter/students/styling.html",
        "Claude (LLM) helped me write and debug the code. The full "
        "conversation is uploaded in this repository.",
        "Andrew Soleviev tested my website and gave me feedback."
    ],
    planning=["pick_a_problem.docx", "design.docx"],
    links=["PUT YOUR GITHUB REPOSITORY LINK HERE",
           "PUT YOUR VIDEO LINK HERE"]
)
hide_debug_information()
set_website_title("Philly Sports History Explorer")
set_website_framed(False)

# This CSS gives every page a light background, colors the headers, and
# makes the buttons look like Philly sports buttons. add_website_css is
# from the Drafter styling page.
add_website_css("""
body {
    background-color: #eef2f7;
}
h1 {
    color: #003366;
}
h3 {
    color: #003366;
}
button {
    margin: 4px;
}
""")


# Global constants (these never change while the site is running)
ALL_TEAMS = "All Teams"
ALL_DECADES = "All Decades"
TEAM_NAMES = ["Phillies", "Eagles", "76ers", "Flyers"]
TEAM_OPTIONS = [ALL_TEAMS] + TEAM_NAMES
DECADE_OPTIONS = [ALL_DECADES, "1880s", "1890s", "1900s", "1910s", "1920s",
                  "1930s", "1940s", "1950s", "1960s", "1970s", "1980s",
                  "1990s", "2000s", "2010s", "2020s"]
EARLIEST_YEAR = 1850
LATEST_YEAR = 2030
NO_EVENTS_MESSAGE = "No events found. Try changing your filters."
NO_FAVORITES_MESSAGE = "You have not saved any moments yet."
UNKNOWN_PEOPLE = "Not listed"


@dataclass
class Event:
    """One moment in Philadelphia sports history."""
    name: str
    year: int
    team: str
    description: str
    key_people: str
    is_championship: bool
    is_favorite: bool


@dataclass
class State:
    """Everything the website needs to remember between pages."""
    events: list[Event]
    selected_team: str
    selected_decade: str
    championships_only: bool
    search_word: str


def make_starting_events() -> list[Event]:
    """Create the list of events the website starts with, oldest first."""
    return [
        Event("Phillies Play Their First Season", 1883, "Phillies",
              "Philadelphia's National League baseball team played its "
              "first season in 1883. It is one of the oldest teams in "
              "all of American professional sports, and it has stayed in "
              "the same city with the same name longer than almost any "
              "other team.",
              "Al Reach (owner)", False, False),
        Event("First National League Pennant", 1915, "Phillies",
              "The Phillies won their first pennant behind pitcher Grover "
              "Cleveland Alexander, who won 31 games that year. Gavvy "
              "Cravath led the league in home runs. They lost the World "
              "Series to the Boston Red Sox in five games.",
              "Grover Cleveland Alexander, Gavvy Cravath", False, False),
        Event("The Eagles Are Founded", 1933, "Eagles",
              "Bert Bell and Lud Wray started the Philadelphia Eagles in "
              "1933. The team was named after the eagle symbol of the "
              "National Recovery Administration, a big part of the New "
              "Deal. Bell later became the commissioner of the NFL.",
              "Bert Bell, Lud Wray", False, False),
        Event("First NFL Championship", 1948, "Eagles",
              "The Eagles beat the Chicago Cardinals 7-0 in a snowstorm at "
              "Shibe Park. The snow was so bad that players had to help "
              "clear the tarp off the field. Steve Van Buren almost missed "
              "the game because of the snow, then scored the only "
              "touchdown.",
              "Steve Van Buren, Greasy Neale (coach)", True, False),
        Event("Back to Back NFL Champions", 1949, "Eagles",
              "The Eagles shut out the Los Angeles Rams 14-0 in the pouring "
              "rain to win their second NFL title in a row. Steve Van Buren "
              "ran for 196 yards in the mud.",
              "Steve Van Buren, Chuck Bednarik, Greasy Neale (coach)",
              True, False),
        Event("The Whiz Kids Win the Pennant", 1950, "Phillies",
              "A young Phillies team nicknamed the Whiz Kids won the "
              "National League pennant on the last day of the season when "
              "Dick Sisler hit a 10th inning home run against the Dodgers. "
              "They lost the World Series to the Yankees.",
              "Robin Roberts, Richie Ashburn, Dick Sisler", False, False),
        Event("Champions at Franklin Field", 1960, "Eagles",
              "The Eagles beat Vince Lombardi's Green Bay Packers 17-13 for "
              "the NFL Championship. It was the only playoff game Lombardi "
              "ever lost. Chuck Bednarik played both offense and defense "
              "and made the final tackle on the last play to save the game.",
              "Chuck Bednarik, Norm Van Brocklin", True, False),
        Event("The 76ers Come to Philadelphia", 1963, "76ers",
              "The Syracuse Nationals moved to Philadelphia and were "
              "renamed the 76ers, after the year 1776 when the "
              "Declaration of Independence was signed here.",
              "Hal Greer, Irv Kosloff and Ike Richman (owners)",
              False, False),
        Event("Jim Bunning's Perfect Game", 1964, "Phillies",
              "Jim Bunning threw a perfect game against the New York Mets "
              "on Father's Day. No Mets batter reached base, and Bunning "
              "had seven kids at home at the time.",
              "Jim Bunning", False, False),
        Event("The Phold of 1964", 1964, "Phillies",
              "The Phillies led the National League by six and a half "
              "games with only 12 games left, then lost 10 games in a row "
              "and missed the World Series. It is still one of the "
              "biggest collapses in baseball history.",
              "Gene Mauch (manager), Dick Allen", False, False),
        Event("76ers Win the NBA Title", 1967, "76ers",
              "Led by Wilt Chamberlain, the 76ers went 68-13, the best "
              "record in NBA history at the time. They beat Bill Russell's "
              "Celtics in the playoffs and then beat the San Francisco "
              "Warriors in the NBA Finals.",
              "Wilt Chamberlain, Hal Greer, Billy Cunningham",
              True, False),
        Event("The Flyers Take the Ice", 1967, "Flyers",
              "The Flyers played their first season as one of six new "
              "teams added to the NHL in 1967. They played at the brand "
              "new Spectrum in South Philadelphia.",
              "Ed Snider (founder)", False, False),
        Event("The 9-73 Season", 1973, "76ers",
              "Only six years after winning a title, the 76ers went 9-73, "
              "which was the worst record in NBA history at the time. It "
              "showed how fast a team can fall apart.",
              "Fred Carter", False, False),
        Event("First Stanley Cup", 1974, "Flyers",
              "The Broad Street Bullies beat the Boston Bruins to become "
              "the first expansion team to win the Stanley Cup. Bernie "
              "Parent shut out Boston 1-0 in the final game and was the "
              "playoff MVP.",
              "Bernie Parent, Bobby Clarke, Fred Shero (coach)",
              True, False),
        Event("Second Stanley Cup in a Row", 1975, "Flyers",
              "The Flyers beat the Buffalo Sabres in six games to win the "
              "Stanley Cup for the second year in a row. Bernie Parent "
              "won the playoff MVP award again.",
              "Bernie Parent, Bobby Clarke, Reggie Leach", True, False),
        Event("Flyers Beat the Soviet Red Army", 1976, "Flyers",
              "The Flyers beat the Soviet Red Army team 4-1 at the "
              "Spectrum. The Soviets were so upset by the Flyers' rough "
              "play that they left the ice for a while. The Flyers were "
              "the only NHL team to beat them on that tour.",
              "Fred Shero (coach), Bobby Clarke", False, False),
        Event("Dr. J Comes to Philly", 1976, "76ers",
              "The 76ers bought Julius Erving's contract from the New York "
              "Nets. Dr. J was famous for his dunks and became one of the "
              "most loved players in Philadelphia history.",
              "Julius Erving", False, False),
        Event("The 35 Game Unbeaten Streak", 1980, "Flyers",
              "From October 1979 to January 1980, the Flyers went 35 games "
              "in a row without a loss. It is still the longest unbeaten "
              "streak in the history of North American pro sports.",
              "Pat Quinn (coach), Pete Peeters", False, False),
        Event("First World Series Title", 1980, "Phillies",
              "After almost 100 years, the Phillies finally won the World "
              "Series by beating the Kansas City Royals in six games. Tug "
              "McGraw jumped in the air after striking out Willie Wilson "
              "for the final out, and Mike Schmidt was the World Series "
              "MVP.",
              "Mike Schmidt, Tug McGraw, Steve Carlton, Pete Rose",
              True, False),
        Event("First Super Bowl Appearance", 1981, "Eagles",
              "Coach Dick Vermeil took the Eagles to Super Bowl XV, their "
              "first Super Bowl, after beating the Cowboys in the NFC "
              "Championship. They lost to the Oakland Raiders 27-10.",
              "Ron Jaworski, Wilbert Montgomery, Dick Vermeil (coach)",
              False, False),
        Event("76ers Sweep the Lakers", 1983, "76ers",
              "Before the playoffs, Moses Malone said the 76ers would win "
              "every round 4-0. They came really close, losing only one "
              "playoff game, and swept the Lakers in the NBA Finals.",
              "Moses Malone, Julius Erving, Maurice Cheeks", True, False),
        Event("Charles Barkley Is Drafted", 1984, "76ers",
              "The 76ers picked Charles Barkley fifth in the NBA Draft. "
              "Sir Charles became an All-Star and one of the most "
              "entertaining players the city ever had.",
              "Charles Barkley", False, False),
        Event("Mike Schmidt's 500th Home Run", 1987, "Phillies",
              "Mike Schmidt hit his 500th career home run against the "
              "Pittsburgh Pirates. He finished his career with 548 home "
              "runs and is seen as one of the best third basemen ever.",
              "Mike Schmidt", False, False),
        Event("Flyers Push the Oilers to Game 7", 1987, "Flyers",
              "The Flyers lost the Stanley Cup Final to Wayne Gretzky's "
              "Edmonton Oilers in seven games. Rookie goalie Ron Hextall "
              "played so well that he won the playoff MVP award even "
              "though his team lost.",
              "Ron Hextall, Tim Kerr", False, False),
        Event("The Fog Bowl", 1988, "Eagles",
              "In a playoff game in Chicago, thick fog rolled in so badly "
              "that players and fans could barely see the field. The "
              "Eagles lost to the Bears 20-12.",
              "Randall Cunningham, Buddy Ryan (coach)", False, False),
        Event("Worst to First Pennant", 1993, "Phillies",
              "The Phillies went from last place to the World Series in "
              "one year with a team full of fun, scrappy players. They "
              "lost to the Toronto Blue Jays when Joe Carter hit a walk "
              "off home run in Game 6.",
              "Lenny Dykstra, John Kruk, Darren Daulton, Curt Schilling",
              False, False),
        Event("The Legion of Doom", 1995, "Flyers",
              "Eric Lindros, John LeClair, and Mikael Renberg formed the "
              "Legion of Doom line, one of the scariest lines in hockey. "
              "Lindros won the Hart Trophy as the NHL's MVP.",
              "Eric Lindros, John LeClair, Mikael Renberg", False, False),
        Event("Allen Iverson Is Drafted", 1996, "76ers",
              "The 76ers picked Allen Iverson first overall. Even though "
              "he was only six feet tall, he became one of the best "
              "scorers in the league and a hero to a lot of fans.",
              "Allen Iverson", False, False),
        Event("Iverson Leads 76ers to the Finals", 2001, "76ers",
              "Allen Iverson won the MVP award and carried the 76ers to "
              "the NBA Finals. In Game 1 he scored 48 points and famously "
              "stepped over Tyronn Lue, but they lost the series to the "
              "Lakers.",
              "Allen Iverson, Dikembe Mutombo, Larry Brown (coach)",
              False, False),
        Event("Fourth and 26", 2004, "Eagles",
              "In a playoff game against the Packers, the Eagles needed 26 "
              "yards on fourth down to keep the game alive. Donovan McNabb "
              "hit Freddie Mitchell for 28 yards, and the Eagles won in "
              "overtime.",
              "Donovan McNabb, Freddie Mitchell", False, False),
        Event("Citizens Bank Park Opens", 2004, "Phillies",
              "The Phillies moved out of Veterans Stadium and into "
              "Citizens Bank Park, a ballpark built just for baseball with "
              "a view of the city skyline.",
              UNKNOWN_PEOPLE, False, False),
        Event("Super Bowl XXXIX", 2005, "Eagles",
              "Donovan McNabb and the Eagles reached the Super Bowl after "
              "three straight losses in the NFC Championship. Terrell Owens "
              "played on a badly hurt leg, but they lost to the New England "
              "Patriots 24-21.",
              "Donovan McNabb, Terrell Owens, Andy Reid (coach)",
              False, False),
        Event("Ryan Howard Wins MVP", 2006, "Phillies",
              "Ryan Howard hit 58 home runs, a team record, and won the "
              "National League MVP award.",
              "Ryan Howard", False, False),
        Event("World Champions Again", 2008, "Phillies",
              "The Phillies beat the Tampa Bay Rays to win their second "
              "World Series. Game 5 was stopped by rain and finished two "
              "days later. Brad Lidge got the last out to finish a perfect "
              "season as closer, and Cole Hamels was the World Series MVP.",
              "Cole Hamels, Brad Lidge, Chase Utley, Jimmy Rollins",
              True, False),
        Event("Roy Halladay's Perfect Game", 2010, "Phillies",
              "Roy Halladay threw a perfect game against the Marlins in "
              "May, and then threw a no-hitter in his very first playoff "
              "start that October against the Reds.",
              "Roy Halladay", False, False),
        Event("Comeback from Down 3-0", 2010, "Flyers",
              "The Flyers came back from being down three games to none "
              "against the Bruins, and in Game 7 they even came back from "
              "a 3-0 deficit. They made it all the way to the Stanley Cup "
              "Final before losing to the Blackhawks in overtime.",
              "Simon Gagne, Mike Richards, Peter Laviolette (coach)",
              False, False),
        Event("Miracle at the New Meadowlands", 2010, "Eagles",
              "Down 31-10 to the Giants with about eight minutes left, the "
              "Eagles scored 28 straight points. DeSean Jackson won the "
              "game by returning a punt for a touchdown as time ran out.",
              "Michael Vick, DeSean Jackson", False, False),
        Event("Joel Embiid Is Drafted", 2014, "76ers",
              "During the rebuilding plan fans call The Process, the "
              "76ers picked Joel Embiid third overall. He missed his first "
              "two seasons with injuries but became a superstar.",
              "Joel Embiid, Sam Hinkie (general manager)", False, False),
        Event("First Super Bowl Win", 2018, "Eagles",
              "The Eagles beat the Patriots 41-33 in Super Bowl LII. "
              "Backup quarterback Nick Foles was the MVP and caught a "
              "touchdown on the Philly Special trick play. Brandon Graham's "
              "strip sack late in the game sealed the win.",
              "Nick Foles, Brandon Graham, Doug Pederson (coach)",
              True, False),
        Event("Bryce Harper Signs", 2019, "Phillies",
              "Bryce Harper signed a 13 year, 330 million dollar contract "
              "with the Phillies, which was the biggest contract in "
              "baseball history at the time.",
              "Bryce Harper", False, False),
        Event("Red October", 2022, "Phillies",
              "The Phillies got into the playoffs as the last wild card "
              "team and went all the way to the World Series. Bryce "
              "Harper's home run in Game 5 of the NLCS sent them there. "
              "They lost to the Houston Astros in six games.",
              "Bryce Harper, Kyle Schwarber, J.T. Realmuto", False, False),
        Event("Super Bowl LVII", 2023, "Eagles",
              "Jalen Hurts ran for three touchdowns and threw for another, "
              "but the Eagles lost to the Kansas City Chiefs 38-35 on a "
              "late field goal.",
              "Jalen Hurts, Nick Sirianni (coach)", False, False),
        Event("Joel Embiid Wins MVP", 2023, "76ers",
              "Joel Embiid led the NBA in scoring and won the MVP award, "
              "the first 76er to win it since Allen Iverson.",
              "Joel Embiid", False, False),
        Event("Second Super Bowl Win", 2025, "Eagles",
              "The Eagles beat the Chiefs 40-22 in Super Bowl LIX and "
              "stopped Kansas City from winning three in a row. The "
              "defense sacked Patrick Mahomes six times, Cooper DeJean had "
              "a pick six on his birthday, and Jalen Hurts was the MVP.",
              "Jalen Hurts, Saquon Barkley, Cooper DeJean", True, False)
    ]


def make_starting_state() -> State:
    """Create the State the website has when it first opens."""
    return State(make_starting_events(), ALL_TEAMS, ALL_DECADES, False, "")


# ---------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------

def get_decade(year: int) -> str:
    """Turn a year like 1983 into the name of its decade, like '1980s'."""
    return str(year // 10 * 10) + "s"


def matches_team(event: Event, selected_team: str) -> bool:
    """Decide if an event belongs to the team the user picked."""
    if selected_team == ALL_TEAMS:
        return True
    return event.team == selected_team


def matches_decade(event: Event, selected_decade: str) -> bool:
    """Decide if an event happened in the decade the user picked."""
    if selected_decade == ALL_DECADES:
        return True
    return get_decade(event.year) == selected_decade


def matches_search(event: Event, search_word: str) -> bool:
    """
    Decide if the search word is in the event's name, description, or
    key people, so users can search for a player's name.
    """
    cleaned_word = search_word.strip().lower()
    if cleaned_word == "":
        return True
    in_name = cleaned_word in event.name.lower()
    in_description = cleaned_word in event.description.lower()
    in_people = cleaned_word in event.key_people.lower()
    return in_name or in_description or in_people


def event_matches_filters(event: Event, state: State) -> bool:
    """Decide if an event passes every filter the user has chosen."""
    if state.championships_only and not event.is_championship:
        return False
    return (matches_team(event, state.selected_team) and
            matches_decade(event, state.selected_decade) and
            matches_search(event, state.search_word))


def find_matching_positions(state: State) -> list[int]:
    """
    Loop through every event and collect the positions (indexes) of the
    ones that match the user's filters. I save positions instead of the
    events so that the buttons can tell the details page which event
    was clicked.
    """
    matching_positions = []
    position = 0
    for event in state.events:
        if event_matches_filters(event, state):
            matching_positions.append(position)
        position = position + 1
    return matching_positions


def count_championships(events: list[Event], team: str) -> int:
    """Count how many championship events a team has."""
    championship_count = 0
    for event in events:
        if event.team == team and event.is_championship:
            championship_count = championship_count + 1
    return championship_count


def count_team_events(events: list[Event], team: str) -> int:
    """Count how many events in the timeline belong to a team."""
    event_count = 0
    for event in events:
        if event.team == team:
            event_count = event_count + 1
    return event_count


def count_favorites(events: list[Event]) -> int:
    """Count how many events the user has saved as favorites."""
    favorite_count = 0
    for event in events:
        if event.is_favorite:
            favorite_count = favorite_count + 1
    return favorite_count


def is_valid_year(year_text: str) -> bool:
    """Decide if the text the user typed is a year the site can use."""
    cleaned_text = year_text.strip()
    if not cleaned_text.isdigit():
        return False
    year = int(cleaned_text)
    return EARLIEST_YEAR <= year and year <= LATEST_YEAR


def is_valid_position(events: list[Event], position: int) -> bool:
    """Decide if a position is a real index in the list of events."""
    return 0 <= position and position < len(events)


def find_insert_position(events: list[Event], year: int) -> int:
    """
    Find where a new event should go so the list stays in order by year.
    The new event goes after any events from the same year.
    """
    insert_position = 0
    for event in events:
        if event.year <= year:
            insert_position = insert_position + 1
    return insert_position


def clean_key_people(key_people_text: str) -> str:
    """Use the people the user typed, or 'Not listed' if it was blank."""
    cleaned_text = key_people_text.strip()
    if cleaned_text == "":
        return UNKNOWN_PEOPLE
    return cleaned_text


def get_team_color(team: str) -> str:
    """Give back the main color of a Philadelphia team."""
    if team == "Phillies":
        return "crimson"
    elif team == "Eagles":
        return "darkgreen"
    elif team == "76ers":
        return "royalblue"
    elif team == "Flyers":
        return "darkorange"
    return "black"


def describe_filters(state: State) -> str:
    """Make a sentence that tells the user which filters are turned on."""
    summary = "Team: " + state.selected_team
    summary = summary + " | Decade: " + state.selected_decade
    if state.championships_only:
        summary = summary + " | Championships only"
    if state.search_word.strip() != "":
        summary = summary + " | Search: " + state.search_word.strip()
    return summary


def make_event_label(event: Event) -> str:
    """Make the short text shown next to an event in a list."""
    label = str(event.year) + " - " + event.team + " - "
    if event.is_championship:
        label = label + "(Champions) "
    if event.is_favorite:
        label = label + "(Saved) "
    return label


def make_colored_box(team: str, content: Div) -> Div:
    """
    Put content inside a white box with a border in the team's color.
    This makes each event stand out from the background.
    """
    box = change_background_color(content, "white")
    box = change_border(box, "solid 3px " + get_team_color(team))
    box = change_padding(box, 8)
    return change_margin(box, 6)


def make_event_row(event: Event, position: int) -> Div:
    """
    Make one colored box for an event with a button that opens its
    details. The Argument sends the event's position to the event_details
    route without the user having to type anything.
    """
    row = Div(
        change_color(bold(make_event_label(event)),
                     get_team_color(event.team)),
        Button(event.name, event_details,
               [Argument("event_position", position)])
    )
    return make_colored_box(event.team, row)


def make_navigation() -> Div:
    """Make the row of buttons that is shown at the bottom of pages."""
    return Div(
        Button("Home", index),
        Button("Explore Events", choose_team),
        Button("Championships", championships_page),
        Button("My Saved Moments", favorites_page),
        Button("Add an Event", add_event_page)
    )


def make_message_page(state: State, title: str, message: str) -> Page:
    """Make a simple page that only shows a title and a message."""
    return Page(state, [
        Header(title),
        message,
        HorizontalRule(),
        make_navigation()
    ])


# ---------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------

@route
def index(state: State) -> Page:
    """Show the home page with the title, directions, and main buttons."""
    event_total = len(state.events)
    saved_total = count_favorites(state.events)
    return Page(state, [
        Header("Philly Sports History Explorer"),
        Div("Explore more than a century of Philadelphia sports history "
            "in one place. Pick a team and a decade to see the moments "
            "that matter."),
        Div(bold("Events in the timeline: " + str(event_total))),
        Div(bold("Moments you have saved: " + str(saved_total))),
        HorizontalRule(),
        Header("New here? Here's how it works:", 3),
        NumberedList([
            "Click Start Exploring and pick a team.",
            "Pick a decade or search for a player.",
            "Click on any event to read the full story.",
            "Save your favorites or add an event of your own."
        ]),
        Div(
            Button("Start Exploring", choose_team),
            Button("View Championships", championships_page),
            Button("My Saved Moments", favorites_page)
        ),
        Div(
            Button("Add an Event", add_event_page),
            Button("About This Site", about_page)
        )
    ])


@route
def choose_team(state: State) -> Page:
    """Show the page where the user picks a team."""
    return Page(state, [
        Header("Step 1: Choose a Team"),
        Div("Which team do you want to explore?"),
        SelectBox("team_choice", TEAM_OPTIONS, state.selected_team),
        LineBreak(),
        Button("Next", set_team),
        HorizontalRule(),
        make_navigation()
    ])


@route
def set_team(state: State, team_choice: str) -> Page:
    """Save the team the user picked and move on to the filters page."""
    if team_choice in TEAM_OPTIONS:
        state.selected_team = team_choice
    else:
        state.selected_team = ALL_TEAMS
    return choose_decade(state)


@route
def choose_decade(state: State) -> Page:
    """Show the page where the user picks a decade and other filters."""
    return Page(state, [
        Header("Step 2: Choose Your Filters"),
        Div("Team: ", change_color(bold(state.selected_team),
                                   get_team_color(state.selected_team))),
        Div("Decade:"),
        SelectBox("decade_choice", DECADE_OPTIONS, state.selected_decade),
        LineBreak(),
        CheckBox("championships_choice", state.championships_only),
        "Championships only",
        LineBreak(),
        Div("Search for a word (optional), like a player's name:"),
        TextBox("search_choice", state.search_word),
        LineBreak(),
        Button("Show Events", set_filters),
        Button("Change Team", choose_team),
        HorizontalRule(),
        make_navigation()
    ])


@route
def set_filters(state: State, decade_choice: str,
                championships_choice: bool, search_choice: str) -> Page:
    """Save the decade, checkbox, and search word, then show the results."""
    if decade_choice in DECADE_OPTIONS:
        state.selected_decade = decade_choice
    else:
        state.selected_decade = ALL_DECADES
    state.championships_only = championships_choice
    state.search_word = search_choice.strip()
    return show_events(state)


@route
def clear_filters(state: State) -> Page:
    """Reset every filter back to how it started and show all events."""
    state.selected_team = ALL_TEAMS
    state.selected_decade = ALL_DECADES
    state.championships_only = False
    state.search_word = ""
    return show_events(state)


@route
def show_events(state: State) -> Page:
    """Show every event that matches the filters the user picked."""
    matching_positions = find_matching_positions(state)
    content = [
        Header("Matching Events"),
        Div(italic(describe_filters(state))),
        HorizontalRule()
    ]
    if len(matching_positions) == 0:
        content.append(NO_EVENTS_MESSAGE)
    else:
        content.append(Div("Found " + str(len(matching_positions)) +
                           " event(s). Click one to read more."))
        for position in matching_positions:
            content.append(make_event_row(state.events[position], position))
    content.append(HorizontalRule())
    content.append(Div(Button("Change Filters", choose_decade),
                       Button("Clear Filters", clear_filters)))
    content.append(make_navigation())
    return Page(state, content)


@route
def event_details(state: State, event_position: int) -> Page:
    """Show all of the information about one event."""
    if not is_valid_position(state.events, event_position):
        return make_message_page(state, "Event Not Found",
                                 "Sorry, that event does not exist.")
    event = state.events[event_position]
    if event.is_championship:
        championship_text = "Yes, this was a championship!"
    else:
        championship_text = "No"
    if event.is_favorite:
        favorite_button_text = "Remove from My Saved Moments"
    else:
        favorite_button_text = "Save to My Saved Moments"
    details_box = Div(
        Div(bold("Year: "), str(event.year)),
        Div(bold("Team: "), event.team),
        Div(bold("Championship: "), championship_text),
        Div(bold("Key people: "), event.key_people),
        Div(bold("What happened: "), event.description)
    )
    return Page(state, [
        change_color(Header(event.name), get_team_color(event.team)),
        make_colored_box(event.team, details_box),
        HorizontalRule(),
        Div(
            Button(favorite_button_text, toggle_favorite,
                   [Argument("event_position", event_position)]),
            Button("Back to Results", show_events)
        ),
        make_navigation()
    ])


@route
def toggle_favorite(state: State, event_position: int) -> Page:
    """Save an event as a favorite, or remove it if it was already saved."""
    if is_valid_position(state.events, event_position):
        event = state.events[event_position]
        if event.is_favorite:
            event.is_favorite = False
        else:
            event.is_favorite = True
    return event_details(state, event_position)


@route
def favorites_page(state: State) -> Page:
    """Show all of the events the user has saved."""
    content = [
        Header("My Saved Moments"),
        Div("These are the moments you saved while exploring."),
        HorizontalRule()
    ]
    position = 0
    for event in state.events:
        if event.is_favorite:
            content.append(make_event_row(event, position))
        position = position + 1
    if count_favorites(state.events) == 0:
        content.append(NO_FAVORITES_MESSAGE)
    content.append(HorizontalRule())
    content.append(make_navigation())
    return Page(state, content)


@route
def championships_page(state: State) -> Page:
    """Show how many titles and events each team has, then every title."""
    title_table = [["Team", "Championships", "Events in Timeline"]]
    for team in TEAM_NAMES:
        title_count = count_championships(state.events, team)
        event_count = count_team_events(state.events, team)
        title_table.append([team, str(title_count), str(event_count)])
    content = [
        Header("Philadelphia Championships"),
        Table(title_table),
        Header("Every Title", 3)
    ]
    position = 0
    for event in state.events:
        if event.is_championship:
            content.append(make_event_row(event, position))
        position = position + 1
    content.append(HorizontalRule())
    content.append(make_navigation())
    return Page(state, content)


@route
def add_event_page(state: State) -> Page:
    """Show the form that lets the user add their own event."""
    return Page(state, [
        Header("Add Your Own Event"),
        Div("Is there a Philly sports moment that is missing? Add it to "
            "the timeline here."),
        Div("Event name:"),
        TextBox("new_name"),
        Div("Year:"),
        TextBox("new_year"),
        Div("Team:"),
        SelectBox("new_team", TEAM_NAMES),
        Div("Key people (optional):"),
        TextBox("new_key_people"),
        Div("What happened:"),
        TextArea("new_description"),
        LineBreak(),
        CheckBox("new_is_championship"),
        "This was a championship",
        LineBreak(),
        Button("Add Event", save_new_event),
        HorizontalRule(),
        make_navigation()
    ])


@route
def save_new_event(state: State, new_name: str, new_year: str,
                   new_team: str, new_key_people: str, new_description: str,
                   new_is_championship: bool) -> Page:
    """Check the form, and if it is filled in right, add the new event."""
    if new_name.strip() == "":
        return make_message_page(state, "Event Not Added",
                                 "Please go back and give the event a name.")
    if not is_valid_year(new_year):
        return make_message_page(
            state, "Event Not Added",
            "Please go back and type a year between " + str(EARLIEST_YEAR) +
            " and " + str(LATEST_YEAR) + ".")
    if new_team not in TEAM_NAMES:
        return make_message_page(state, "Event Not Added",
                                 "Please go back and pick a team.")
    year = int(new_year.strip())
    new_event = Event(new_name.strip(), year, new_team,
                      new_description.strip(),
                      clean_key_people(new_key_people),
                      new_is_championship, False)
    insert_position = find_insert_position(state.events, year)
    state.events.insert(insert_position, new_event)
    return event_details(state, insert_position)


@route
def about_page(state: State) -> Page:
    """Show information about the website and how to use it."""
    return Page(state, [
        Header("About This Site"),
        Div("Philadelphia has a long sports history, but the information "
            "is spread out across a lot of different websites. Philly "
            "Sports History Explorer puts the biggest moments from the "
            "Phillies, Eagles, 76ers, and Flyers in one place."),
        Header("How to Use It", 3),
        BulletedList([
            "Click Start Exploring and pick a team.",
            "Pick a decade, check the box if you only want championships, "
            "or type a word to search for, like a player's name.",
            "Click an event to read what happened and who was involved.",
            "Save the moments you like and find them in My Saved Moments.",
            "Add your own event if something is missing."
        ]),
        Header("Team Colors", 3),
        Div(change_color(bold("Phillies"), get_team_color("Phillies")),
            " | ",
            change_color(bold("Eagles"), get_team_color("Eagles")),
            " | ",
            change_color(bold("76ers"), get_team_color("76ers")),
            " | ",
            change_color(bold("Flyers"), get_team_color("Flyers"))),
        Div(italic("Note: Super Bowls are listed under the year the game "
                   "was actually played.")),
        HorizontalRule(),
        make_navigation()
    ])


# ---------------------------------------------------------------------
# Unit tests
# ---------------------------------------------------------------------

def make_test_events() -> list[Event]:
    """Create a small list of events that is only used by the tests."""
    return [
        Event("First Stanley Cup", 1974, "Flyers", "Beat the Bruins.",
              "Bernie Parent", True, False),
        Event("First World Series Title", 1980, "Phillies",
              "Tug McGraw got the last out.", "Mike Schmidt", True, False),
        Event("First Super Bowl Appearance", 1981, "Eagles",
              "Lost to the Raiders.", "Ron Jaworski", False, False)
    ]


def make_test_state() -> State:
    """Create a small State that is only used by the tests."""
    return State(make_test_events(), ALL_TEAMS, ALL_DECADES, False, "")


# Tests for the helper functions
assert_equal(get_decade(1983), "1980s")
assert_equal(get_decade(2008), "2000s")
assert_equal(get_decade(1960), "1960s")

assert_equal(matches_team(make_test_events()[0], ALL_TEAMS), True)
assert_equal(matches_team(make_test_events()[0], "Flyers"), True)
assert_equal(matches_team(make_test_events()[0], "Eagles"), False)

assert_equal(matches_decade(make_test_events()[1], ALL_DECADES), True)
assert_equal(matches_decade(make_test_events()[1], "1980s"), True)
assert_equal(matches_decade(make_test_events()[1], "1970s"), False)

assert_equal(matches_search(make_test_events()[1], ""), True)
assert_equal(matches_search(make_test_events()[1], "  MCGRAW "), True)
assert_equal(matches_search(make_test_events()[1], "world series"), True)
assert_equal(matches_search(make_test_events()[1], "schmidt"), True)
assert_equal(matches_search(make_test_events()[1], "hockey"), False)

assert_equal(event_matches_filters(make_test_events()[2],
                                   make_test_state()), True)
assert_equal(event_matches_filters(
    make_test_events()[2],
    State(make_test_events(), ALL_TEAMS, ALL_DECADES, True, "")), False)
assert_equal(event_matches_filters(
    make_test_events()[1],
    State(make_test_events(), "Phillies", "1980s", True, "tug")), True)

assert_equal(find_matching_positions(make_test_state()), [0, 1, 2])
assert_equal(find_matching_positions(
    State(make_test_events(), "Eagles", ALL_DECADES, False, "")), [2])
assert_equal(find_matching_positions(
    State(make_test_events(), ALL_TEAMS, "1980s", False, "")), [1, 2])
assert_equal(find_matching_positions(
    State(make_test_events(), ALL_TEAMS, ALL_DECADES, True, "")), [0, 1])
assert_equal(find_matching_positions(
    State(make_test_events(), "76ers", ALL_DECADES, False, "")), [])
assert_equal(find_matching_positions(
    State(make_test_events(), ALL_TEAMS, ALL_DECADES, False,
          "jaworski")), [2])
assert_equal(find_matching_positions(
    State([], ALL_TEAMS, ALL_DECADES, False, "")), [])

assert_equal(count_championships(make_test_events(), "Flyers"), 1)
assert_equal(count_championships(make_test_events(), "Eagles"), 0)
assert_equal(count_championships([], "Phillies"), 0)
assert_equal(count_championships(make_starting_events(), "Eagles"), 5)
assert_equal(count_championships(make_starting_events(), "Phillies"), 2)
assert_equal(count_championships(make_starting_events(), "76ers"), 2)
assert_equal(count_championships(make_starting_events(), "Flyers"), 2)

assert_equal(count_team_events(make_test_events(), "Flyers"), 1)
assert_equal(count_team_events(make_test_events(), "76ers"), 0)
assert_equal(count_team_events([], "Eagles"), 0)

assert_equal(count_favorites(make_test_events()), 0)
assert_equal(count_favorites(
    [Event("Test", 2000, "76ers", "Test event.", "Nobody", False, True)]), 1)

assert_equal(is_valid_year("1980"), True)
assert_equal(is_valid_year(" 2025 "), True)
assert_equal(is_valid_year("nineteen eighty"), False)
assert_equal(is_valid_year(""), False)
assert_equal(is_valid_year("12"), False)
assert_equal(is_valid_year("3000"), False)

assert_equal(is_valid_position(make_test_events(), 0), True)
assert_equal(is_valid_position(make_test_events(), 2), True)
assert_equal(is_valid_position(make_test_events(), 3), False)
assert_equal(is_valid_position(make_test_events(), -1), False)

assert_equal(find_insert_position(make_test_events(), 1900), 0)
assert_equal(find_insert_position(make_test_events(), 1980), 2)
assert_equal(find_insert_position(make_test_events(), 2020), 3)
assert_equal(find_insert_position([], 2020), 0)

assert_equal(clean_key_people("  Nick Foles "), "Nick Foles")
assert_equal(clean_key_people(""), UNKNOWN_PEOPLE)
assert_equal(clean_key_people("   "), UNKNOWN_PEOPLE)

assert_equal(get_team_color("Eagles"), "darkgreen")
assert_equal(get_team_color("Phillies"), "crimson")
assert_equal(get_team_color(ALL_TEAMS), "black")

assert_equal(describe_filters(make_test_state()),
             "Team: All Teams | Decade: All Decades")
assert_equal(describe_filters(
    State([], "Flyers", "1970s", True, "cup")),
    "Team: Flyers | Decade: 1970s | Championships only | Search: cup")

assert_equal(make_event_label(make_test_events()[0]),
             "1974 - Flyers - (Champions) ")
assert_equal(make_event_label(make_test_events()[2]), "1981 - Eagles - ")
assert_equal(make_event_label(
    Event("Test", 2000, "76ers", "Test event.", "Nobody", False, True)),
    "2000 - 76ers - (Saved) ")

assert_equal(make_starting_state().selected_team, ALL_TEAMS)
assert_equal(len(make_starting_events()), 44)

# make_colored_box, make_event_row, make_navigation, and make_message_page
# build styled components and Buttons, so they are tested through the
# routes below instead of by themselves.

# Tests for the routes. Most of them check the State that comes back in
# the Page, since that is what the route is supposed to change.
assert_equal(index(make_test_state()).state, make_test_state())
assert_equal(choose_team(make_test_state()).state, make_test_state())
assert_equal(choose_decade(make_test_state()).state, make_test_state())
assert_equal(about_page(make_test_state()).state, make_test_state())
assert_equal(add_event_page(make_test_state()).state, make_test_state())
assert_equal(championships_page(make_test_state()).state, make_test_state())

assert_equal(set_team(make_test_state(), "Eagles").state,
             State(make_test_events(), "Eagles", ALL_DECADES, False, ""))
assert_equal(set_team(make_test_state(), "Not A Team").state,
             State(make_test_events(), ALL_TEAMS, ALL_DECADES, False, ""))

assert_equal(
    set_filters(make_test_state(), "1980s", True, " tug ").state,
    State(make_test_events(), ALL_TEAMS, "1980s", True, "tug"))
assert_equal(
    set_filters(make_test_state(), "Not A Decade", False, "").state,
    State(make_test_events(), ALL_TEAMS, ALL_DECADES, False, ""))

assert_equal(
    clear_filters(State(make_test_events(), "Flyers", "1970s", True,
                        "cup")).state,
    make_test_state())

assert_equal(NO_EVENTS_MESSAGE in show_events(make_test_state()).content,
             False)
assert_equal(
    NO_EVENTS_MESSAGE in show_events(
        State(make_test_events(), "76ers", ALL_DECADES, False, "")).content,
    True)
# 3 things at the top, 1 "Found" line, 3 events, and 3 things at the bottom
assert_equal(len(show_events(make_test_state()).content), 10)
assert_equal(
    len(show_events(State(make_test_events(), "Eagles", ALL_DECADES,
                          False, "")).content), 8)

assert_equal(event_details(make_test_state(), 1).state, make_test_state())
assert_equal(
    "Sorry, that event does not exist." in
    event_details(make_test_state(), 99).content, True)

assert_equal(
    toggle_favorite(make_test_state(), 0).state.events[0].is_favorite, True)
assert_equal(
    toggle_favorite(toggle_favorite(make_test_state(), 0).state,
                    0).state.events[0].is_favorite, False)
assert_equal(toggle_favorite(make_test_state(), 99).state, make_test_state())

assert_equal(
    NO_FAVORITES_MESSAGE in favorites_page(make_test_state()).content, True)
assert_equal(
    NO_FAVORITES_MESSAGE in favorites_page(
        toggle_favorite(make_test_state(), 2).state).content, False)

assert_equal(
    save_new_event(make_test_state(), "Flyers Beat the Soviets", "1976",
                   "Flyers", "Fred Shero", "Won 4-1.",
                   False).state.events[1],
    Event("Flyers Beat the Soviets", 1976, "Flyers", "Won 4-1.",
          "Fred Shero", False, False))
assert_equal(
    save_new_event(make_test_state(), "Mystery Game", "1990", "76ers",
                   "", "Something happened.", False).state.events[3],
    Event("Mystery Game", 1990, "76ers", "Something happened.",
          UNKNOWN_PEOPLE, False, False))
assert_equal(
    len(save_new_event(make_test_state(), "Second Super Bowl Win", "2025",
                       "Eagles", "Jalen Hurts", "Beat the Chiefs.",
                       True).state.events), 4)
assert_equal(
    save_new_event(make_test_state(), "", "1976", "Flyers", "", "Won 4-1.",
                   False).state, make_test_state())
assert_equal(
    save_new_event(make_test_state(), "Bad Year", "abc", "Flyers", "", "",
                   False).state, make_test_state())
assert_equal(
    save_new_event(make_test_state(), "Bad Team", "1976", "Cowboys", "", "",
                   False).state, make_test_state())


start_server(make_starting_state())
