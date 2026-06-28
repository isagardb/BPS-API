import tornado.ioloop
from app.application_builder import TornadoApplicationBuilder

def main():
    app, settings = (
        TornadoApplicationBuilder()
        .add_settings()
        .add_database()
        .add_repositories()
        .add_services()
        .build()
    )

    app.listen(settings.app_port)

    print(f"Server started at http://localhost:{settings.app_port}")

    tornado.ioloop.IOLoop.current().start()

if __name__ == "__main__":
    main()