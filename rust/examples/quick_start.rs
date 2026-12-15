use crawlora_christies::{ChristiesArtistsParams, Client, ModelChristiesArtistsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .christies
        .artists(ChristiesArtistsParams {
            ..Default::default()
        })
        .await?;
    let data: ModelChristiesArtistsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
