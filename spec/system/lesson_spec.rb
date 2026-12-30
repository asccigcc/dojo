require "rails_helper"

RSpec.describe "Best-practice lessons" do
  let!(:lesson) { create(:exercise, :lesson, title: "01 · No mutable defaults") }

  before do
    lesson_runner
    sign_in_as("Ana")
  end

  # Behavior always passes; the practice check passes once the code stops
  # using a mutable default (as the real runner's B006 rule would decide).
  def lesson_runner
    fake = ScriptedRunnerClient.new do |payload|
      code = ScriptedRunnerClient.code_of(payload)
      applied = !code.include?("=[]")
      RunResult.new(status: applied ? "passed" : "failed", tests: { "runs" => 2 },
        checks: { "behavior" => "passed", "practice" => applied ? "passed" : "failed",
                  "violations" => applied ? [] : [ { "rule" => "B006" } ] },
        failures: applied ? [] : [ { "name" => "Practice · B006", "kind" => "practice", "message" => "Default to None.",
                                     "location" => "line 1" } ])
    end
    allow(RunnerClient).to receive(:for).and_return(fake)
  end

  it "lists lessons under Python · Best practices in the catalog and on Today" do
    click_on "Python"
    expect(page).to have_css("article", text: "01 · No mutable defaults")

    click_on "Catalog"
    expect(find("section#python section[data-kind='lesson']")).to have_css("h3", text: "Best practices")
    expect(find("section#python section[data-kind='lesson']")).to have_link("01 · No mutable defaults")
  end

  it "shows the practice, then reports both checks live as the learner refactors" do
    visit exercise_path(lesson)
    expect(page).to have_text("The practice.")
    expect(page).to have_css("[data-editor-mode='python'] .cm-content", text: "items=[]")
    wait_for_stream_connection
    mark_page

    click_on "Run"
    expect(page).to have_css("#check_behavior", text: "Passed")
    expect(page).to have_css("#check_practice", text: "Failed")
    expect(page).to have_css("#results", text: "Default to None.")

    type_code("def add(item, items=None):\n    return [*(items or []), item]")
    click_on "Run"

    expect(page).to have_css("#check_practice", text: "Passed")
    expect(page).to have_css("#parts", text: "Practice applied.")
    expect(page_not_reloaded?).to be(true)
  end
end
