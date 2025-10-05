from bookmyshow import app, db, Movie  


with app.app_context():
    movies = [
        ("Pathaan", "Action thriller starring SRK.", 200, 50, "pathaan.jpg"),
        ("KGF 2", "Epic action drama.", 250, 40, "kgf2.jpg"),
        ("RRR", "Blockbuster with NTR & Ram Charan.", 220, 60, "rrr.jpg"),
        ("Spider", "Marvel's latest superhero film.", 300, 30, "spider.jpg"),
        ("Avatar 2", "Sci-fi adventure in Pandora.", 350, 70, "avatar2.jpg"),
        ("Dune", "Epic sci-fi adventure in a desert planet.", 280, 50, "dune.jpg", 4000),
        ("Black Panther 2", "Marvel's action-packed superhero film.", 320, 40, "blackpanther2.jpg", 4500),
        ("Thor: Love and Thunder", "Thor returns in a new adventure.", 300, 60, "thor.jpg", 4300),
        ("John Wick 4", "Action-packed thriller starring Keanu Reeves.", 270, 35, "johnwick4.jpg", 4800),
        ("Mission Impossible 7", "Ethan Hunt on a new impossible mission.", 350, 55, "mi7.jpg", 4700),
    ]
    

 
    for title, desc, price, seats, image in movies:
      
        if not Movie.query.filter_by(title=title).first():
            db.session.add(Movie(title=title, desc=desc, price=price, available_seats=seats, image=image))

    db.session.commit()
    print("Movies added successfully!")
