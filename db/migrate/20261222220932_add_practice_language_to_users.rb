class AddPracticeLanguageToUsers < ActiveRecord::Migration[8.1]
  def change
    add_column :users, :practice_language, :string, null: false, default: "ruby"
  end
end
