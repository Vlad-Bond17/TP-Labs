from database import Base, engine, Session
from models import Category, Product
 
def main():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    session=Session()
    try:
        print(" CREATE ")
        decorations = Category(name="Новогодние украшения")
        gifts = Category(name="Подарки")
        session.add_all([decorations, gifts])
        session.commit()
        tree = Product(name="Ёлка", price=5000, category=decorations)
        garland = Product(name="Гирлянда", price=1200, category=decorations)
        present = Product(name="костюм пирата", price=2500, category=gifts)
        session.add_all([tree, garland, present])
        session.commit()
        print("Категории и товары созданы")
 

        print("\n READ ")
 
        categories = session.query(Category).all()
        for category in categories:
            print(f"\nКатегория: {category.name}")
            for product in category.products:
                print(f"{product.name} — {product.price} руб.")
 

        print("\n UPDATE ")
        product = session.query(Product).filter_by(name="Ёлка").first()
        product.category = gifts
        session.commit()
 
        print(f"{product.name} перемещена в категорию {product.category.name}")
 

        print("\n DELETE ")
        session.delete(decorations)
        session.commit()
 
        print("Категория Новогодние украшения и все её товары удалены")
 
    finally:
        session.close()
 
if __name__ == "__main__":
    main()