require "rails_helper"

RSpec.describe "Practice language" do
  let(:user) { create(:user) }

  before { sign_in(user) }

  it "switches Today to Python and remembers it" do
    create(:exercise, :python, title: "A1 · Slice it")

    patch practice_language_path, params: { user: { practice_language: "python" } }

    expect(response).to redirect_to(root_path)
    expect(user.reload.practice_language).to eq("python")
    follow_redirect!
    expect(response.body).to include("Today&#39;s practice: Python", "A1 · Slice it")
  end

  it "rejects unknown languages" do
    patch practice_language_path, params: { user: { practice_language: "cobol" } }

    expect(user.reload.practice_language).to eq("ruby")
    expect(flash[:alert]).to be_present
  end
end
