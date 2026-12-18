export function getAll(url, items = []) {
    return fetch(url)
        .then((response) => {
            if (!response.ok) {
                throw new Error(`Error: ${response.status}`)
            }
            return response.json()
        })
        .then((data) => {
            const all = items.concat(data.results)
            return data.next ? getAll(data.next, all) : all
        })
}