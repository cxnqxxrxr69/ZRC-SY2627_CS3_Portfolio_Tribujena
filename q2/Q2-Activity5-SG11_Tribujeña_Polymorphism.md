1. What do all the methods (`move()`, `special_move()`, `use()`) in the previous activities have in common?
   - They each share the same method name (interface) across different, unrelated classes, but implement different behaviors depending on the object calling them. Because of this, a single function or loop can call the method on any of those objects without needing to know their specific class (duck typing / polymorphism).

2. How does this activity show polymorphism in a gaming context?
   - In a game, different characters, vehicles, or items can respond to the same command or action (like `special_move()` or `use()`) in their own unique way. For example, pressing the same "attack" or "use" button triggers a different effect depending on which character or item is currently active, without needing separate code for each type.

3. Can you think of other examples where the same action behaves differently depending on the character or item?
   - `attack()`: A warrior swings a sword, an archer shoots an arrow, and a mage casts a spell.
   - `interact()`: Opening a door, talking to an NPC, or picking up an item.
   - `equip()`: Equipping armor increases defense, while equipping a weapon increases attack damage.