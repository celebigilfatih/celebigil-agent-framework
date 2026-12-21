function transition(state, event) {
  if (event.type === 'select') {
    return {
      selected: event.value,
      confirmed: state.confirmed,
      error: null
    };
  }

  if (event.type === 'response') {
    if (event.status === 200) {
      return {
        selected: state.selected,
        confirmed: event.body.language,
        error: null
      };
    }

    if (event.status === 400 || event.status === 403) {
      return {
        selected: state.selected,
        confirmed: state.confirmed,
        error: event.status
      };
    }
  }

  if (event.type === 'network') {
    return {
      selected: state.selected,
      confirmed: state.confirmed,
      error: 'network'
    };
  }

  return state;
}
