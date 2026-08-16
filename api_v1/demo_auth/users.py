from auth import utils as auth_utils
from users.schemas import UserSchema

john = UserSchema(
    username="Demetrius",
    password=auth_utils.hash_password("mouse"),
    email="john@gmail.com",
)

sam = UserSchema(
    username="Sam",
    password=auth_utils.hash_password("horse"), 
    email="sam@gmail.com"
)

alex = UserSchema(
    username="alex", 
    password=auth_utils.hash_password("alex"), 
    email="alex@gmail.com"
)

loki = UserSchema(
    username="loki", 
    password=auth_utils.hash_password("loki"), 
    email="loki@gmail.com"
)


users_db: dict[str, UserSchema] = {
    john.username: john,
    sam.username: sam,
    alex.username: alex,
}
