# import json
# from pathlib import Path

# import streamlit as st
# import streamlit.components.v1 as components

# # ─── Page config ──────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="WFS Solution Network",
#     page_icon="🔗",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ─── Load data ─────────────────────────────────────────────────────────────────
# DATA_PATH = Path(__file__).parent / "data" / "solutions.json"


# @st.cache_data
# def load_data():
#     with open(DATA_PATH) as f:
#         return json.load(f)


# data = load_data()
# phases = data["phases"]
# n_phases = len(phases)

# # Build flat solution lookup { id -> {**sol, phase_name, phase_idx} }
# solutions = {}
# for pi, phase in enumerate(phases):
#     for sol in phase["solutions"]:
#         solutions[sol["id"]] = {**sol, "phase_name": phase["name"], "phase_idx": pi}


import streamlit as st
# from streamlit_flow import streamlit_flow
from streamlit_flow.elements import StreamlitFlowNode, StreamlitFlowEdge
from streamlit_flow.state import StreamlitFlowState

nodes = [StreamlitFlowNode(id='1', pos=(100, 100), data={'content': 'Node 1'}, node_type='input', source_position='right'),
	StreamlitFlowNode('2', (350, 50), {'content': 'Node 2'}, 'default', 'right', 'left'),
	StreamlitFlowNode('3', (350, 150), {'content': 'Node 3'}, 'default', 'right', 'left'),
	StreamlitFlowNode('4', (600, 100), {'content': 'Node 4'}, 'output', target_position='left')]

edges = [StreamlitFlowEdge('1-2', '1', '2', animated=True),
	StreamlitFlowEdge('1-3', '1', '3', animated=True),
	StreamlitFlowEdge('2-4', '2', '4', animated=True),
	StreamlitFlowEdge('3-4', '3', '4', animated=True)]

if 'minimap_controls_state' not in st.session_state:
	st.session_state.minimap_controls_state = StreamlitFlowState(nodes, edges)

streamlit_flow('minimap_controls_flow',
		st.session_state.minimap_controls_state,
		fit_view=True,
		show_minimap=True,
		show_controls=True,
		hide_watermark=True)
      
# import streamlit as st
# from streamlit_flow import streamlit_flow
# from streamlit_flow.elements import StreamlitFlowNode, StreamlitFlowEdge 
# from streamlit_flow.state import StreamlitFlowState
# from streamlit_flow.layouts import TreeLayout
        
# nodes = [StreamlitFlowNode(id='1', pos=(0, 0), data={'content': 'Node 1'}, node_type='input', source_position='right'),
#         StreamlitFlowNode('2', (0, 0), {'content': 'Node 2'}, 'default', 'right', 'left'),
#         StreamlitFlowNode('3', (0, 0), {'content': 'Node 3'}, 'default', 'right', 'left'),
#         StreamlitFlowNode('4', (0, 0), {'content': 'Node 4'}, 'output', target_position='left'),
#         StreamlitFlowNode('5', (0, 0), {'content': 'Node 5'}, 'output', target_position='left'),
#         StreamlitFlowNode('6', (0, 0), {'content': 'Node 6'}, 'output', target_position='left'),
#         StreamlitFlowNode('7', (0, 0), {'content': 'Node 7'}, 'output', target_position='left'),]

# edges = [StreamlitFlowEdge('1-2', '1', '2', animated=True),
#         StreamlitFlowEdge('1-3', '1', '3', animated=True),
#         StreamlitFlowEdge('2-4', '2', '4', animated=True),
#         StreamlitFlowEdge('2-5', '2', '5', animated=True),
#         StreamlitFlowEdge('3-6', '3', '6', animated=True),
#         StreamlitFlowEdge('3-7', '3', '7', animated=True),
#         ]

# if 'flow_state' not in st.session_state:
#     st.session_state.state = StreamlitFlowState(nodes, edges)

# streamlit_flow('tree_layout', st.session_state.flow_state, layout=TreeLayout(direction='right'), fit_view=True)


# import streamlit as st
# from streamlit_flow import streamlit_flow
# from streamlit_flow.elements import StreamlitFlowNode, StreamlitFlowEdge
# from streamlit_flow.state import StreamlitFlowState
# from streamlit_flow.layouts import TreeLayout

# nodes = [StreamlitFlowNode(id='1', pos=(100, 100), data={'content': 'Node 1'}, node_type='input', source_position='right', draggable=False),
# 		StreamlitFlowNode('2', (350, 50), {'content': 'Node 2'}, 'default', 'right', 'left', draggable=False),
# 		StreamlitFlowNode('3', (350, 150), {'content': 'Node 3'}, 'default', 'right', 'left', draggable=False),
# 		StreamlitFlowNode('4', (600, 100), {'content': 'Node 4'}, 'output', target_position='left', draggable=False)]

# edges = [StreamlitFlowEdge('1-2', '1', '2', animated=True),
# 		StreamlitFlowEdge('1-3', '1', '3', animated=True),
# 		StreamlitFlowEdge('2-4', '2', '4', animated=True),
# 		StreamlitFlowEdge('3-4', '3', '4', animated=True)]

# if 'click_interact_state' not in st.session_state:
# 	st.session_state.click_interact_state = StreamlitFlowState(nodes, edges)

# st.markdown(StreamlitFlowEdge)

# updated_state = streamlit_flow('ret_val_flow',
# 				st.session_state.click_interact_state,
# 				fit_view=True,
# 				get_node_on_click=True,
# 				get_edge_on_click=True)

# st.write(f"Clicked on: {updated_state.selected_id}")

