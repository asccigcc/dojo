class AddLessonSupport < ActiveRecord::Migration[8.1]
  def change
    # Best-practice lessons: which ruff rules / AST checks define "practice applied".
    add_column :exercises, :practice_rules, :json, null: false, default: {}
    # Per-check outcome of a lesson run: { behavior:, practice:, violations: }.
    add_column :submissions, :checks, :json, null: false, default: {}
  end
end
