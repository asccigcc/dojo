require "rails_helper"

RSpec.describe "Practicing Python" do
  let!(:runner) { script_runner }

  before do
    create(:exercise, title: "A1 · Count words")
    create(:exercise, :python, title: "A1 · Count with Counter", category: "collections")
    create(:exercise, :problem, :python_problem, title: "Refill Tracker (Python)", parts_count: 2)
    sign_in_as("Ana")
  end

  it "switches Today to Python with the language toggle and keeps it" do
    expect(page).to have_css("h1", text: "Today's practice: Ruby")

    click_on "Python"

    expect(page).to have_css("h1", text: "Today's practice: Python")
    expect(page).to have_css("article", text: "A1 · Count with Counter")
    expect(page).to have_css("article", text: "Refill Tracker (Python)")
    visit root_path
    expect(page).to have_css("h1", text: "Today's practice: Python")
  end

  it "opens a Python problem in a Python editor and runs it through the Python runner" do
    click_on "Python"
    within("article", text: "Refill Tracker (Python)") { click_on "Start" }

    expect(page).to have_css("[data-editor-mode='python'] .cm-content", text: "class Counter:")
    wait_for_stream_connection
    mark_page
    type_code("# solved part 1")
    click_on "Run"

    expect(page).to have_css("#results", text: "Passed")
    expect(page).to have_css("#parts", text: /part 2 of 2/i)
    expect(page_not_reloaded?).to be(true)
    expect(RunnerClient).to have_received(:for).with("python")
    expect(runner.payloads.last).to include(mode: "pytest", entry: "tests/test_counter.py")
  end

  it "runs a Python warm-up and shows the Python data rules" do
    click_on "Python"
    within("article", text: "A1 · Count with Counter") { click_on "Start" }
    find("summary", text: "Data available to your code").click
    expect(page).to have_text("3 is not 3.0")

    wait_for_stream_connection
    type_code("Counter(WORDS)")
    click_on "Run"

    expect(page).to have_css("#results", text: "Passed")
    expect(runner.payloads.last[:files].keys).to eq(%w[prelude.py answer.py expected.py])
  end

  it "lists Python separately in the catalog" do
    click_on "Catalog"

    expect(page).to have_css("section#python h2", text: "Python")
    expect(find("section#python")).to have_css("h4", text: /set c: collections/i)
    expect(find("section#ruby")).to have_link("A1 · Count words")
  end
end
