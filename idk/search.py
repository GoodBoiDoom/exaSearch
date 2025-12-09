from exa_py import Exa
def main():
    try:
        exa=Exa('cd14b9ac-2c3f-4733-a793-1ffb68768ecb')
        
        query = input("Search? :")
        response = exa.search(
            query,
            num_results=5,
            type='keyword',
            include_domains=[
                'https://www.youtube.com',
                'https://twitter.com',
                'https://www.reddit.com'
            ]
        )
        
        for result in response.results:
            print(f'Title: {result.title}')
            print(f'URL: {result.url}')
            print(f' {result.text}')
            print()
            
    except Exception as e:
        print(f"An error occurred (check your proxy): {e}")

if __name__ == "__main__":
    main()