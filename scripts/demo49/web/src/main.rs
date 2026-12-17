use axum::{routing::get, Json, Router};
use serde::Serialize;
#[derive(Serialize)] struct Hello { message: &'static str }
async fn hello() -> Json<Hello> { Json(Hello { message: "hello, world" }) }
#[tokio::main]
async fn main() {
    let app = Router::new().route("/", get(hello));
    let listener = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
    println!("listening on {}", listener.local_addr().unwrap());
    if std::env::args().any(|a| a == "--serve") { axum::serve(listener, app).await.unwrap(); }
}
