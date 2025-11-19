from fasthtml.common import *
from agent import Agent
import json

app, rt = fast_app()

# Initialize agent
agent = Agent()

# Store messages as tuples (user_message, response)
messages = []

# Store cart items as dict {product_name: {"quantity": int, "color": str}}
cart = {}


@rt('/')
def get():
    global messages, cart
    messages = []
    cart = {}

    return Titled("E-Commerce App",

        # 🔥 Background wrapper
        Div(
            # MAIN PAGE LAYOUT WRAPPER
            Div(
                # ------------------ CHAT + CART SECTIONS ------------------
                Div(

                    # -------- LEFT: CHAT --------
                    Div(
                        H3("Chat", style='''
                            margin-bottom: 10px;
                            color: #333;
                            font-size: 24px;
                            font-weight: bold;
                        '''),
                        Div(
                            id='chat-result',
                            style='''
                                flex: 1;
                                overflow-y: auto;
                                padding: 10px;
                                border-radius: 8px;
                                margin-bottom: 10px;
                                max-height: calc(80vh - 100px);
                                background-color: #f4f6f9;
                            '''
                        ),
                        style='''
                            flex: 1;
                            display: flex;
                            flex-direction: column;
                            padding: 20px;
                            border-right: 2px solid #ddd;
                            overflow: hidden;
                            background-color: #fff;
                            border-radius: 10px;
                            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
                        '''
                    ),

                    # -------- RIGHT: CART --------
                    Div(
                        H3("Cart items", style='''
                            margin-bottom: 10px;
                            color: #333;
                            font-size: 24px;
                            font-weight: bold;
                        '''),
                        Div(
                            id='cart-result',
                            style='''
                                flex: 1;
                                overflow-y: auto;
                                padding: 10px;
                                background-color: #f9f9f9;
                                border-radius: 8px;
                                max-height: calc(80vh - 100px);
                            '''
                        ),
                        style='''
                            flex: 1;
                            display: flex;
                            flex-direction: column;
                            padding: 20px;
                            overflow: hidden;
                            background-color: #fff;
                            border-radius: 10px;
                            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
                        '''
                    ),

                    style='''
                        display: flex;
                        height: 75vh;
                        overflow: hidden;
                        padding: 10px;
                        gap: 20px;
                    '''
                ),

                # ------------------ INPUT FORM ------------------
                Form(
                    Div(
                        Input(
                            id='prompt',
                            name='prompt',
                            placeholder='Enter your text here ...',
                            required=True,
                            style='''
                                flex: 4;
                                padding: 12px 14px;
                                margin-right: 10px;
                                font-size: 16px;
                                border-radius: 8px;
                                border: 1px solid #ccc;
                                background-color: #f9f9f9;
                                color: #333;
                            '''
                        ),
                        Button(
                            'Send',
                            type='submit',
                            style='''
                                flex: 1;
                                padding: 12px;
                                background-color:green;
                                color: white;
                                font-size: 16px;
                                border-radius: 8px;
                                border: none;
                                cursor: pointer;
                            '''
                        ),
                        style='''
                            display: flex;
                            align-items: center;
                            gap: 10px;
                            margin-top: 10px;
                        '''
                    ),
                    hx_post='/submit',
                    hx_target='#chat-result',
                    hx_swap='innerHTML',
                    **{'hx-on::after-request': 'this.reset()'},
                    style='''
                        position: sticky;
                        bottom: 0;
                        background: white;
                        padding: 15px;
                        border-top: 1px solid #ddd;
                    '''
                ),

                # 🔥 Full background color
                style='''
                    background-color: #f0f2f5;
                    min-height: 100vh;
                    padding: 20px;
                    border-radius: 10px;
                '''
            )
        )
    )


@rt('/submit')
async def post(prompt: str):
    try:
        response = await agent.get_response_async(prompt, cart_context=cart)

        chat_message = ""
        try:
            cleaned_response = response.strip()
            if cleaned_response.startswith('```'):
                lines = cleaned_response.split('\n')
                cleaned_response = '\n'.join(lines[1:-1]).strip()

            response_data = json.loads(cleaned_response)
            action = response_data.get('action')

            # ------------ ADD TO CART ------------
            if action == 'add':
                items = response_data.get('items', [])
                added_items = []

                for item in items:
                    product_name = item.get('name', 'Unknown')
                    quantity = item.get('quantity', 1)
                    color = item.get('color', '')
                    if not color or not color.strip() or color.strip() == '#':
                        color = agent.generate_color_from_title(product_name)

                    attributes = item.get('attributes', '')
                    cart_key = f"{product_name} ({attributes})" if attributes else product_name

                    if cart_key in cart:
                        cart[cart_key]['quantity'] += quantity
                    else:
                        cart[cart_key] = {'quantity': quantity, 'color': color}

                    added_items.append(f"{quantity} {cart_key}")

                chat_message = f"Added {', '.join(added_items)} to cart"

            # ------------ REMOVE FROM CART ------------
            elif action == 'remove':
                product_name = response_data.get('name', 'Unknown')
                remove_quantity = response_data.get('quantity', 0)

                found_key = None
                for key in list(cart.keys()):
                    if key.startswith(product_name):
                        found_key = key
                        break

                if found_key:
                    current_quantity = cart[found_key]['quantity']

                    if remove_quantity == 0 or remove_quantity >= current_quantity:
                        del cart[found_key]
                        chat_message = f"Removed {found_key} from cart"
                    else:
                        cart[found_key]['quantity'] -= remove_quantity
                        chat_message = (
                            f"Removed {remove_quantity} {found_key} from cart "
                            f"(Remaining: {cart[found_key]['quantity']})"
                        )
                else:
                    chat_message = f"{product_name} not found in cart"

            else:
                chat_message = response

        except (json.JSONDecodeError, TypeError):
            chat_message = response

        # ------------ BUILD CHAT DISPLAY ------------
        messages.append((prompt, chat_message))

        chat_display = []
        for user_msg, bot_msg in messages:
            chat_display.append(
                Div(
                    Div(
                        user_msg,
                        style='''
                            display: inline-block;
                            padding: 12px 16px;
                            background-color: #0084ff;
                            color: white;
                            border-radius: 18px;
                            max-width: 70%;
                            word-wrap: break-word;
                            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
                        '''
                    ),
                    style='text-align: right; margin-bottom: 10px;'
                )
            )
            chat_display.append(
                Div(
                    Div(
                        bot_msg,
                        style='''
                            display: inline-block;
                            padding: 12px 16px;
                            background-color: #e4e6eb;
                            color: #050505;
                            border-radius: 18px;
                            max-width: 70%;
                            word-wrap: break-word;
                            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
                        '''
                    ),
                    style='text-align: left; margin-bottom: 14px;'
                )
            )

        # ------------ BUILD CART DISPLAY ------------
        cart_display = []
        for product_name, item_data in cart.items():
            quantity = item_data['quantity']
            bg_color = item_data['color']
            text_color = agent.get_text_color(bg_color)

            cart_display.append(
                Div(
                    Div(
                        product_name,
                        style=f'font-weight: bold; font-size: 20px; color: {text_color};'
                    ),
                    Div(
                        f'Quantity: {quantity}',
                        style=f'font-size: 16px; color: {text_color}; margin-top: 8px;'
                    ),
                    style=f'''
                        margin-bottom: 10px;
                        padding: 20px;
                        background-color: {bg_color};
                        border-radius: 10px;
                        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
                    '''
                )
            )

        return Div(
            Div(*chat_display),
            Div(*cart_display, id='cart-result', hx_swap_oob='true')
        )

    except Exception as e:
        return Div(f"Error: {str(e)}", style='color: red; padding: 10px;')


serve(port=5004)
