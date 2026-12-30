namespace :dojo do
  desc "Import exercises from content/ into the database (idempotent upsert by slug)"
  task import: :environment do
    Content::Importer.new.call.each do |language, counts|
      puts "Dojo content imported (#{language}): #{counts[:problems]} problems, #{counts[:warmups]} warm-up reps, " \
           "#{counts[:lessons]} best-practice lessons."
    end
  end
end
