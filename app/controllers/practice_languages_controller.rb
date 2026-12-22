# Switches the language Today's practice serves. Remembered on the user.
class PracticeLanguagesController < ApplicationController
  def update
    if current_user.update(params.expect(user: [ :practice_language ]))
      redirect_to root_path
    else
      redirect_to root_path, alert: current_user.errors.full_messages.to_sentence
    end
  end
end
