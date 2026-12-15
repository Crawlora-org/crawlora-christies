require_relative "lib/crawlora/christies/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-christies"
  spec.version = Crawlora::Christies::VERSION
  spec.summary = "Christie’s API client for Crawlora (20 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Christie’s API. Access auction calendars, lots, results, artists, departments, and private-sale listings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=christies-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-christies", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-christies/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
